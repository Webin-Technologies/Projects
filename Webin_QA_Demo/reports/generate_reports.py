#!/usr/bin/env python3
"""Generate evidence-based, discipline-specific QA reports from real test artifacts."""
from __future__ import annotations
import argparse, csv, json, math, statistics, xml.etree.ElementTree as ET
from collections import defaultdict, Counter
from datetime import datetime, timezone
from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image as PDFImage
from xml.sax.saxutils import escape
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

KNOWN = ["Manual QA","UI QA","API QA","Database QA","Mobile QA","Performance QA"]
STATUSES = {"PASSED","FAILED","ERROR","BLOCKED","SKIPPED","NOT_RUN"}
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ARTIFACTS = ROOT / "test-results"
DEFAULT_OUTPUT = ROOT / "reports" / "generated"

def status_of(value):
    v=(value or "NOT_RUN").strip().upper()
    return {"PASS":"PASSED","FAIL":"FAILED"}.get(v, v if v in STATUSES else "NOT_RUN")

def classify(path):
    p=str(path).lower()
    if "playwright" in p or "selenium" in p or "ui" in p: return "UI QA"
    if "database" in p or "jdbc" in p: return "Database QA"
    if "mobile" in p or "appium" in p: return "Mobile QA"
    if "api" in p or "restassured" in p or "surefire" in p: return "API QA"
    return "Automation QA"

def load_junit(root):
    suites=defaultdict(list)
    for file in root.rglob("*.xml"):
        try: node=ET.parse(file).getroot()
        except (ET.ParseError,OSError): continue
        if node.tag not in ("testsuite","testsuites"): continue
        group=classify(file)
        nodes=[node] if node.tag=="testsuite" else list(node.iter("testsuite"))
        for suite in nodes:
            for case in suite.findall("testcase"):
                fail=case.find("failure"); err=case.find("error"); skip=case.find("skipped")
                st="FAILED" if fail is not None else "ERROR" if err is not None else "SKIPPED" if skip is not None else "PASSED"
                detail=(fail.get("message") or fail.text or "") if fail is not None else (err.get("message") or err.text or "") if err is not None else (skip.get("message") or "") if skip is not None else ""
                suites[group].append({"suite":group,"test_id":case.get("classname",""),"test_name":case.get("name","Unnamed test"),"status":st,"duration_s":float(case.get("time",0) or 0),"details":str(detail)[:3000],"source":str(file.relative_to(root))})
    return suites

def load_manual(root):
    out=defaultdict(list); file=root/"manual-execution.csv"
    if not file.exists(): return out
    with file.open(encoding="utf-8-sig",newline="") as f:
        for row in csv.DictReader(f):
            suite=row.get("suite") or "Manual QA"
            out[suite].append({"suite":suite,"test_id":row.get("test_id",""),"test_name":row.get("test_name") or row.get("test_id","Manual test"),"status":status_of(row.get("status")),"duration_s":0.0,"details":row.get("actual_result",""),"actual_result":row.get("actual_result",""),"defect_id":row.get("defect_id",""),"evidence":row.get("evidence",""),"source":"manual-execution.csv","environment":row.get("environment",""),"build":row.get("build","")})
    return out

def load_jmeter(root):
    out=[]
    for file in root.rglob("*.jtl"):
        try:
            with file.open(encoding="utf-8-sig",newline="") as f:
                sample=f.read(8192); f.seek(0)
                if not sample.strip(): continue
                dialect=csv.Sniffer().sniff(sample,delimiters=",;\t")
                for r in csv.DictReader(f,dialect=dialect):
                    def number(*keys):
                        for k in keys:
                            try:
                                if r.get(k) not in (None,""): return float(r[k])
                            except (ValueError,TypeError): pass
                        return 0.0
                    out.append({"label":r.get("label","Sampler"),"success":str(r.get("success","")).lower()=="true","elapsed_ms":number("elapsed"),"latency_ms":number("Latency","latency"),"timestamp_ms":number("timeStamp","timestamp"),"response_code":r.get("responseCode",""),"thread":r.get("threadName",""),"source":str(file.relative_to(root))})
        except (OSError,csv.Error,UnicodeError): continue
    return out

def summary(cases):
    c=Counter(x["status"] for x in cases)
    executed=c["PASSED"]+c["FAILED"]+c["ERROR"]
    return {"planned":len(cases),"executed":executed,"passed":c["PASSED"],"failed":c["FAILED"]+c["ERROR"],"blocked":c["BLOCKED"],"skipped":c["SKIPPED"],"not_run":c["NOT_RUN"],"pass_rate_pct":(100*c["PASSED"]/executed if executed else None),"completion_pct":(100*executed/len(cases) if cases else None),"duration_s":sum(x.get("duration_s",0) for x in cases)}

def percentile(values,p):
    v=sorted(values)
    return v[min(len(v)-1,max(0,math.ceil(p*len(v))-1))]

def performance_stats(samples):
    if not samples:return {}
    times=[x["elapsed_ms"] for x in samples]
    stamps=[x["timestamp_ms"] for x in samples if x["timestamp_ms"]>0]
    span=(max(stamps)-min(stamps))/1000 if len(stamps)>1 else 0
    return {"samples":len(samples),"successful_samples":sum(x["success"] for x in samples),"failed_samples":sum(not x["success"] for x in samples),"error_rate_pct":100*sum(not x["success"] for x in samples)/len(samples),"avg_ms":statistics.mean(times),"median_ms":statistics.median(times),"p90_ms":percentile(times,.90),"p95_ms":percentile(times,.95),"p99_ms":percentile(times,.99),"min_ms":min(times),"max_ms":max(times),"throughput_per_sec":len(samples)/span if span>0 else None}

def make_charts(out,suites,perf,samples):
    paths={}
    labels=list(suites)
    if labels:
        fig,ax=plt.subplots(figsize=(10,4.5)); passed=[suites[n]["passed"] for n in labels]; failed=[suites[n]["failed"] for n in labels]
        ax.bar(labels,passed,label="Passed"); ax.bar(labels,failed,bottom=passed,label="Failed")
        ax.set_title("Executed test outcomes by discipline"); ax.set_ylabel("Test cases"); ax.tick_params(axis="x",rotation=20); ax.legend(); fig.tight_layout()
        paths["execution"]=out/"execution-by-discipline.png"; fig.savefig(paths["execution"],dpi=160); plt.close(fig)
    if perf:
        keys=["avg_ms","median_ms","p90_ms","p95_ms","p99_ms"]; vals=[perf[k] for k in keys]
        fig,ax=plt.subplots(figsize=(8,3.7)); ax.bar(["Average","Median","P90","P95","P99"],vals); ax.set_title("JMeter response-time distribution"); ax.set_ylabel("Milliseconds"); fig.tight_layout()
        paths["latency"]=out/"jmeter-latency-percentiles.png"; fig.savefig(paths["latency"],dpi=160); plt.close(fig)
        by_code=Counter(x["response_code"] or "Unknown" for x in samples)
        fig,ax=plt.subplots(figsize=(8,3.5)); ax.bar(list(by_code),list(by_code.values())); ax.set_title("JMeter response codes"); ax.set_ylabel("Samples"); ax.set_xlabel("HTTP response code"); fig.tight_layout()
        paths["codes"]=out/"jmeter-response-codes.png"; fig.savefig(paths["codes"],dpi=160); plt.close(fig)
    return paths

def add_doc_table(doc,headers,rows):
    t=doc.add_table(rows=1,cols=len(headers)); t.style="Light Shading Accent 1"
    for c,h in zip(t.rows[0].cells,headers): c.text=str(h)
    for row in rows:
        cells=t.add_row().cells
        for c,v in zip(cells,row): c.text=str(v if v is not None else "")
    return t

def discipline_insights(name,cases,samples,perf):
    lines=[]
    if name=="Performance QA":
        if perf: lines += [f"JMeter samples: {perf['samples']}",f"Error rate: {perf['error_rate_pct']:.2f}%",f"Average / p95 / p99: {perf['avg_ms']:.2f} / {perf['p95_ms']:.2f} / {perf['p99_ms']:.2f} ms",f"Throughput: {perf['throughput_per_sec']:.2f} samples/sec" if perf["throughput_per_sec"] is not None else "Throughput: unavailable; timestamp span is insufficient"]
        else: lines.append("No JMeter JTL supplied. Performance execution is NOT RUN; no latency or throughput conclusion is available.")
    elif name=="API QA":
        codes=Counter(x.get("response_code","") for x in samples)
        lines.append("API suite counts are based on JUnit/manual artifacts. HTTP response-code analysis requires endpoint-level API result export.")
        if codes: lines.append("JMeter response codes: "+", ".join(f"{k or 'Unknown'}={v}" for k,v in codes.items()))
    elif name=="Database QA": lines.append("Database conclusions require JDBC JUnit XML and/or sanitized SQL validation output. No database performance claim is inferred from API tests.")
    elif name=="Mobile QA": lines.append("Attach device model, OS version, app build, screenshots and device logs. The current Appium starter proves session/UI-hierarchy availability only, not complete app workflow coverage.")
    elif name=="UI QA": lines.append("Attach Playwright HTML report, JUnit XML, traces, screenshots, browser/version and viewport. Retries and flaky tests should be reported separately when source artifacts expose them.")
    else: lines.append("Manual test details, evidence IDs and defect references are sourced from the completed execution CSV. Empty fields remain unavailable.")
    return lines

def write_docx(path,title,cases,suite_summaries,perf,samples,metadata,charts,name):
    d=Document(); sec=d.sections[0]; sec.orientation=WD_ORIENT.LANDSCAPE; sec.page_width,sec.page_height=sec.page_height,sec.page_width; sec.top_margin=Inches(.45); sec.bottom_margin=Inches(.45); sec.left_margin=Inches(.45); sec.right_margin=Inches(.45)
    p=d.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; r=p.add_run(title); r.bold=True; r.font.size=Pt(22); r.font.color.rgb=RGBColor(23,54,93)
    p=d.add_paragraph("Evidence-based QA delivery report"); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    d.add_heading("1. Engagement and execution context",1)
    add_doc_table(d,["Field","Value"],[[k,v] for k,v in metadata.items()])
    s=summary(cases); d.add_heading("2. Executive summary",1)
    add_doc_table(d,["Planned","Executed","Passed","Failed","Blocked","Skipped","Not run","Pass rate","Completion"],[[s["planned"],s["executed"],s["passed"],s["failed"],s["blocked"],s["skipped"],s["not_run"],f'{s["pass_rate_pct"]:.2f}%' if s["pass_rate_pct"] is not None else "N/A",f'{s["completion_pct"]:.2f}%' if s["completion_pct"] is not None else "N/A"]])
    d.add_paragraph("Pass rate = passed / (passed + failed + error). Blocked, skipped and not-run tests are excluded. Completion = executed / planned.")
    d.add_heading("3. Discipline analysis",1)
    for line in discipline_insights(name,cases,samples,perf): d.add_paragraph(line,style="List Bullet")
    if name=="Performance QA" and perf:
        add_doc_table(d,["Metric","Value","Unit"],[[k, f"{v:.3f}" if isinstance(v,float) else v, "ms" if k.endswith("_ms") else "%" if k.endswith("_pct") else "samples/sec" if k=="throughput_per_sec" else "samples"] for k,v in perf.items()])
    if charts.get("execution") and name=="Consolidated QA": d.add_heading("4. Execution visualization",1); d.add_picture(str(charts["execution"]),width=Inches(6.5))
    if name=="Performance QA":
        for key in ("latency","codes"):
            if charts.get(key): d.add_picture(str(charts[key]),width=Inches(6.1))
    d.add_heading("5. Detailed test results",1)
    add_doc_table(d,["Suite","Test ID","Test name","Status","Duration (s)","Defect","Evidence","Details"],[[x.get("suite"),x.get("test_id"),x.get("test_name"),x.get("status"),f'{x.get("duration_s",0):.3f}',x.get("defect_id",""),x.get("evidence",""),(x.get("details","") or x.get("source",""))[:500]] for x in cases])
    d.add_heading("6. Defects, risks and exclusions",1)
    defects=[x for x in cases if x.get("defect_id") or x["status"] in ("FAILED","ERROR","BLOCKED")]
    if defects: add_doc_table(d,["Test","Status","Defect ID","Observed detail"],[[x.get("test_id"),x["status"],x.get("defect_id",""),x.get("details","")] for x in defects])
    else:d.add_paragraph("No defect records were supplied in the input artifacts. This does not mean no defects exist.")
    d.add_heading("7. QA recommendation and limitations",1)
    d.add_paragraph("Recommendation must be completed by the responsible QA lead after reviewing scope, critical failures, open defects, exclusions and evidence. This generated report does not automatically approve a release.")
    d.add_paragraph("Missing artifacts are NOT RUN. Performance data applies only to the supplied JTL workload and environment; it is not an SLA or production capacity claim.")
    d.save(path)

def write_pdf(path,title,cases,perf,samples,metadata,charts,name):
    st=getSampleStyleSheet(); story=[Paragraph(title,st["Title"]),Paragraph("Evidence-based QA delivery report",st["Normal"]),Spacer(1,8),Paragraph("1. Engagement and execution context",st["Heading2"])]
    story.append(Table([["Field","Value"]]+[[k,str(v)] for k,v in metadata.items()],colWidths=[130,570]))
    s=summary(cases); story += [Paragraph("2. Executive summary",st["Heading2"]),Table([["Planned","Executed","Passed","Failed","Blocked","Skipped","Not run","Pass rate","Completion"],[s["planned"],s["executed"],s["passed"],s["failed"],s["blocked"],s["skipped"],s["not_run"],f'{s["pass_rate_pct"]:.2f}%' if s["pass_rate_pct"] is not None else "N/A",f'{s["completion_pct"]:.2f}%' if s["completion_pct"] is not None else "N/A"]])]
    story.append(Paragraph("3. Discipline analysis",st["Heading2"]))
    for line in discipline_insights(name,cases,samples,perf):story.append(Paragraph("• "+line,st["BodyText"]))
    if name=="Performance QA" and perf: story.append(Table([["Metric","Value"]]+[[k,str(v)] for k,v in perf.items()]))
    if name=="Consolidated QA" and charts.get("execution"): story += [Paragraph("4. Execution visualization",st["Heading2"]),PDFImage(str(charts["execution"]),width=470,height=210)]
    if name=="Performance QA":
        for key in ("latency","codes"):
            if charts.get(key):story.append(PDFImage(str(charts[key]),width=440,height=200))
    story.append(Paragraph("5. Detailed test results",st["Heading2"]))
    cell_style=ParagraphStyle("ReportCell",parent=st["BodyText"],fontName="Helvetica",fontSize=6.5,leading=8,spaceAfter=0)
    head_style=ParagraphStyle("ReportHead",parent=cell_style,fontName="Helvetica-Bold",textColor=colors.white)
    raw=[["Suite","Test ID","Test","Status","Seconds","Defect","Evidence"]]+[[x.get("suite",""),x.get("test_id",""),x.get("test_name",""),x["status"],f'{x.get("duration_s",0):.2f}',x.get("defect_id",""),x.get("evidence","")] for x in cases]
    data=[[Paragraph(escape(str(v if v is not None else "")),head_style if ri==0 else cell_style) for v in row] for ri,row in enumerate(raw)]
    story.append(Table(data,repeatRows=1,colWidths=[80,75,210,65,55,90,140],splitByRow=1,style=TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17365D")),("GRID",(0,0),(-1,-1),.3,colors.grey),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#EEF3F8")])])))
    story += [Paragraph("6. Defects, risks and exclusions",st["Heading2"]),Paragraph("Review failed, errored and blocked tests above. No defect record supplied is not evidence that no defects exist.",st["BodyText"]),Paragraph("7. QA recommendation and limitations",st["Heading2"]),Paragraph("A QA lead must review evidence and complete the release recommendation. Missing artifacts are NOT RUN. Performance values apply only to the supplied workload and environment.",st["BodyText"])]
    SimpleDocTemplate(str(path),pagesize=landscape(A4),rightMargin=24,leftMargin=24,topMargin=24,bottomMargin=24).build(story)

def write_xlsx(path,cases,suites,perf,samples):
    w=Workbook(); ws=w.active; ws.title="Executive Summary"
    ws.append(["Discipline","Planned","Executed","Passed","Failed","Blocked","Skipped","Not run","Pass rate %","Completion %"])
    for name,s in suites.items():ws.append([name,s["planned"],s["executed"],s["passed"],s["failed"],s["blocked"],s["skipped"],s["not_run"],s["pass_rate_pct"],s["completion_pct"]])
    ws.freeze_panes="A2"; ws.auto_filter.ref=ws.dimensions
    for c in ws[1]:c.font=Font(bold=True,color="FFFFFF");c.fill=PatternFill("solid",fgColor="17365D")
    ch=BarChart();ch.title="Passed and failed tests by discipline";ch.y_axis.title="Test cases";ch.add_data(Reference(ws,min_col=4,max_col=5,min_row=1,max_row=ws.max_row),titles_from_data=True);ch.set_categories(Reference(ws,min_col=1,min_row=2,max_row=ws.max_row));ch.height=8;ch.width=16;ws.add_chart(ch,"L2")
    detail=w.create_sheet("Test Case Details"); detail.append(["Suite","Test ID","Test Name","Status","Duration (s)","Details","Defect ID","Evidence","Source"])
    for x in cases:detail.append([x.get("suite"),x.get("test_id"),x.get("test_name"),x.get("status"),x.get("duration_s",0),x.get("details"),x.get("defect_id"),x.get("evidence"),x.get("source")])
    perfws=w.create_sheet("JMeter Performance");perfws.append(["Metric","Value","Unit"])
    for k,v in perf.items():perfws.append([k,v,"ms" if k.endswith("_ms") else "%" if k.endswith("_pct") else "samples/sec" if k=="throughput_per_sec" else "samples"])
    raw=w.create_sheet("JMeter Samples");raw.append(["Sampler","Success","Elapsed ms","Latency ms","Timestamp ms","Response code","Thread","Source"])
    sample_limit=500
    for x in samples[:sample_limit]:raw.append([x["label"],x["success"],x["elapsed_ms"],x["latency_ms"],x["timestamp_ms"],x["response_code"],x["thread"],x["source"]])
    raw["J1"]="Export note"; raw["J2"]=f"Showing first {min(len(samples),sample_limit)} of {len(samples)} JMeter samples. Full raw JTL remains in the workflow artifact."
    for sh in w.worksheets:
        sh.freeze_panes="A2"
        if sh.max_row>1:sh.auto_filter.ref=sh.dimensions
        for c in sh[1]:c.font=Font(bold=True,color="FFFFFF");c.fill=PatternFill("solid",fgColor="17365D")
        for col in sh.columns:
            letter=get_column_letter(col[0].column);sh.column_dimensions[letter].width=min(48,max(12,max(len(str(c.value or "")) for c in col)+2))
        sh.sheet_view.showGridLines=False
    w.save(path)


def write_html(path, cases, suites, perf, samples, metadata, charts):
    """Create a browser-viewable interactive QA report dashboard."""
    payload = json.dumps({"metadata": metadata, "suites": suites, "performance": perf,
                          "cases": cases, "samples": samples[:500], "samples_total": len(samples),
                          "charts": {k: Path(v).name for k, v in charts.items()}},
                         ensure_ascii=False).replace("</", "<\\/")
    template = """<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Webin Technologies | QA Execution Reports</title>
<style>
:root{--navy:#17365d;--ink:#1e293b;--muted:#64748b;--line:#dbe3ed;--bg:#f4f7fb}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 Arial,sans-serif}
header{background:linear-gradient(120deg,#102b4e,#245b91);color:white;padding:30px max(20px,calc((100% - 1180px)/2))}
header h1{margin:0;font-size:28px}main{max-width:1180px;margin:24px auto;padding:0 18px}
.meta,.panel,.metric{background:white;border:1px solid var(--line);border-radius:12px;padding:16px;margin-bottom:16px}
.meta{display:flex;flex-wrap:wrap;gap:8px 24px;color:var(--muted);font-size:13px}
h2{font-size:20px;color:var(--navy);margin:0 0 12px}.cards,.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:12px}
.metric small{display:block;color:var(--muted)}.metric strong{font-size:25px;color:var(--navy)}
.suite{background:white;border:1px solid var(--line);border-radius:10px;padding:14px}.suite h3{margin:0;color:var(--navy)}
.suite p{margin:5px 0;color:var(--muted);font-size:13px}
.scroll{overflow:auto;max-height:540px;border:1px solid var(--line);border-radius:8px}
table{width:100%;border-collapse:collapse;font-size:13px}th,td{text-align:left;padding:9px;border-bottom:1px solid var(--line);vertical-align:top}
th{background:#edf3f9;color:var(--navy);position:sticky;top:0}
.pill{display:inline-block;padding:2px 8px;border-radius:16px;background:#e8eef6;font-size:12px}
.PASSED{background:#dcfce7;color:#166534}.FAILED,.ERROR{background:#fee2e2;color:#991b1b}.NOT_RUN{background:#f1f5f9;color:#475569}
.filters{display:flex;gap:10px;flex-wrap:wrap;margin:12px 0}.filters input,.filters select{padding:9px;border:1px solid var(--line);border-radius:7px}
img.chart{max-width:100%;height:auto;border:1px solid var(--line);border-radius:8px;margin:8px 0}
footer{padding:22px 0;color:var(--muted);font-size:12px}
</style></head><body><header><h1>Webin Technologies | QA Execution Reports</h1>
<p>Consolidated browser view of all available testing evidence.</p><nav><a style="color:white" href="downloads.html">Download PDF, Word and Excel reports</a></nav></header><main>
<section class="meta" id="meta"></section><section><h2>Execution overview</h2><div class="cards" id="metrics"></div></section>
<section class="panel"><h2>Testing discipline summary</h2><div class="grid" id="suites"></div></section>
<section class="panel"><h2>Execution charts</h2><div id="charts"></div></section>
<section class="panel"><h2>Detailed test execution</h2><div class="filters">
<input id="search" placeholder="Search test, ID, suite or defect">
<select id="suite"><option value="">All disciplines</option></select>
<select id="status"><option value="">All statuses</option><option>PASSED</option><option>FAILED</option><option>ERROR</option><option>BLOCKED</option><option>SKIPPED</option><option>NOT_RUN</option></select></div>
<div class="scroll"><table><thead><tr><th>Discipline</th><th>Test ID</th><th>Test name</th><th>Status</th><th>Duration</th><th>Details / evidence</th></tr></thead><tbody id="cases"></tbody></table></div></section>
<section class="panel"><h2>Performance details</h2><div id="perf"></div><div class="scroll"><table><thead><tr><th>Sampler</th><th>Success</th><th>Elapsed ms</th><th>Latency ms</th><th>Response code</th><th>Thread</th></tr></thead><tbody id="samples"></tbody></table></div></section>
<footer>Missing artifacts remain NOT RUN. Review raw evidence before release decisions. This report does not automatically approve a release.</footer></main>
<script type="application/json" id="data">__DATA__</script><script>
var D=JSON.parse(document.getElementById('data').textContent);
function esc(v){return String(v==null?'':v).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fmt(v){return v==null?'N/A':Number(v).toFixed(2)}
function fmtPct(v){return v==null?'N/A':Number(v).toFixed(2)+'%'}
document.getElementById('meta').innerHTML=Object.keys(D.metadata).map(function(k){return '<span><b>'+esc(k)+':</b> '+esc(D.metadata[k])+'</span>'}).join('');
var totals={planned:0,executed:0,passed:0,failed:0,blocked:0,skipped:0,not_run:0};
Object.keys(D.suites).forEach(function(k){Object.keys(totals).forEach(function(x){totals[x]+=(D.suites[k][x]||0)})});
var metricNames=[['Planned','planned'],['Executed','executed'],['Passed','passed'],['Failed / Error','failed'],['Blocked','blocked'],['Skipped','skipped'],['Not run','not_run']];
document.getElementById('metrics').innerHTML=metricNames.map(function(x){return '<div class="metric"><small>'+x[0]+'</small><strong>'+totals[x[1]]+'</strong></div>'}).join('');
document.getElementById('suites').innerHTML=Object.keys(D.suites).map(function(n){var s=D.suites[n];return '<article class="suite"><h3>'+esc(n)+'</h3><p>Planned: '+s.planned+' · Executed: '+s.executed+'</p><p>Passed: '+s.passed+' · Failed: '+s.failed+' · Blocked: '+s.blocked+'</p><p>Skipped: '+s.skipped+' · Not run: '+s.not_run+'</p><p>Pass rate: '+fmtPct(s.pass_rate_pct)+' · Completion: '+fmtPct(s.completion_pct)+'</p></article>'}).join('');
document.getElementById('charts').innerHTML=Object.keys(D.charts).map(function(k){return '<h3>'+esc(k)+'</h3><img class="chart" src="'+esc(D.charts[k])+'" alt="'+esc(k)+' chart">' }).join('')||'<p>No chart data available.</p>';
document.getElementById('perf').innerHTML=Object.keys(D.performance||{}).map(function(k){return '<span class="pill">'+esc(k)+': '+fmt(D.performance[k])+'</span> '}).join('')||'<p>No JMeter JTL supplied. Performance execution is NOT RUN.</p>';
var sel=document.getElementById('suite');Array.from(new Set(D.cases.map(function(x){return x.suite||'Unknown'}))).forEach(function(n){sel.add(new Option(n,n))});
function render(){var q=document.getElementById('search').value.toLowerCase(),su=sel.value,st=document.getElementById('status').value;
var rows=D.cases.filter(function(x){return (!su||x.suite===su)&&(!st||x.status===st)&&JSON.stringify(x).toLowerCase().indexOf(q)>=0});
document.getElementById('cases').innerHTML=rows.map(function(x){return '<tr><td>'+esc(x.suite)+'</td><td>'+esc(x.test_id)+'</td><td>'+esc(x.test_name)+'</td><td><span class="pill '+esc(x.status)+'">'+esc(x.status)+'</span></td><td>'+fmt(x.duration_s)+' s</td><td>'+esc(x.details||x.source)+(x.defect_id?' · Defect: '+esc(x.defect_id):'')+(x.evidence?' · Evidence: '+esc(x.evidence):'')+'</td></tr>'}).join('')||'<tr><td colspan="6">No matching test records.</td></tr>'}
['search','suite','status'].forEach(function(id){document.getElementById(id).addEventListener('input',render)});render();
document.getElementById('samples').innerHTML=(D.samples||[]).map(function(x){return '<tr><td>'+esc(x.label)+'</td><td>'+x.success+'</td><td>'+x.elapsed_ms+'</td><td>'+x.latency_ms+'</td><td>'+esc(x.response_code)+'</td><td>'+esc(x.thread)+'</td></tr>'}).join('')||'<tr><td colspan="6">No JMeter samples supplied.</td></tr>';
if(D.samples_total>(D.samples||[]).length){document.querySelector('#samples').closest('.panel').querySelector('h2').textContent='Performance details (showing first '+(D.samples||[]).length+' of '+D.samples_total+' samples)';}
</script></body></html>"""
    path.write_text(template.replace("__DATA__", payload), encoding="utf-8")

AUTO_CASE_MAP = {
    ("store displays seeded products", "UI QA"): "TC-003",
    ("add-to-cart action provides confirmation", "UI QA"): "TC-005",
    ("small mobile viewport has no document-level horizontal overflow", "UI QA"): "TC-016",
    ("cart buttons have product-specific accessible names", "UI QA"): "TC-019",
    ("malformed JSON returns a controlled 400 response", "UI QA"): "TC-020",
    ("seededProductIsVisible", "UI QA"): "TC-003",
    ("addToCartShowsConfirmation", "UI QA"): "TC-005",
    ("health", "API QA"): "TC-015",
    ("listProducts", "API QA"): "TC-002",
    ("getKnownProduct", "API QA"): "TC-007",
    ("createProduct", "API QA"): "TC-009",
    ("rejectInvalidPrice", "API QA"): "TC-012",
    ("unknownProductReturns404", "API QA"): "TC-008",
    ("canInsertAndReadProduct", "Database QA"): "TC-022",
    ("negativeStockIsRejected", "Database QA"): "TC-023",
}


def write_downloads(path, suites):
    """Create a simple page with direct links to every generated report format."""
    rows=[]
    names=[("Consolidated QA","consolidated-qa")]
    names += [(name,"".join(c.lower() if c.isalnum() else "-" for c in name).strip("-")) for name in suites]
    for label,stem in names:
        for ext,kind in [("pdf","PDF"),("docx","Word"),("xlsx","Excel")]:
            filename=f"{stem}-report.{ext}" if stem!="consolidated-qa" else f"consolidated-qa-report.{ext}"
            if (path.parent/filename).exists():
                rows.append(f'<tr><td>{label}</td><td>{kind}</td><td><a download href="{filename}">Download {kind}</a></td></tr>')
    html="""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Webin Technologies | Download QA Reports</title><style>
body{margin:0;background:#f4f7fb;color:#1e293b;font:15px/1.5 Arial,sans-serif}
header{background:#17365d;color:white;padding:28px max(20px,calc((100% - 1000px)/2))}
main{max-width:1000px;margin:28px auto;padding:0 18px}.panel{background:white;border:1px solid #dbe3ed;border-radius:12px;padding:20px}
h1{margin:0 0 5px}h2{color:#17365d}a{color:#145da0;font-weight:600}
table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:12px;border-bottom:1px solid #dbe3ed}th{background:#edf3f9;color:#17365d}
nav{margin-top:12px}nav a{color:white;margin-right:18px}footer{color:#64748b;font-size:12px;margin-top:18px}
</style></head><body><header><h1>Webin Technologies | QA Report Downloads</h1><p>Choose the report discipline and file format.</p><nav><a href="index.html">View execution dashboard</a></nav></header>
<main><section class="panel"><h2>Available reports</h2><table><thead><tr><th>Report</th><th>Format</th><th>Action</th></tr></thead><tbody>__ROWS__</tbody></table>
<footer>Reports are generated from the latest published workflow artifacts. Check the report's build, commit and environment before using it for a release decision. Missing test evidence remains NOT RUN.</footer></section></main></body></html>"""
    path.write_text(html.replace("__ROWS__","".join(rows)),encoding="utf-8")

def main():
    p=argparse.ArgumentParser();p.add_argument("--artifacts",type=Path,default=DEFAULT_ARTIFACTS);p.add_argument("--output",type=Path,default=DEFAULT_OUTPUT);p.add_argument("--commit",default="unknown");p.add_argument("--environment",default="not supplied");p.add_argument("--build",default="not supplied");p.add_argument("--project",default="Webin QA Demo");a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    by=load_manual(a.artifacts)
    automated=load_junit(a.artifacts)
    indexed={x.get("test_id"):x for items in by.values() for x in items if x.get("test_id")}
    supplemental_automation=[]
    for discipline,items in automated.items():
        for result in items:
            mapped=AUTO_CASE_MAP.get((result.get("test_name",""),discipline))
            if mapped and mapped in indexed:
                target=indexed[mapped]
                prior=target.get("status","NOT_RUN")
                current=result["status"]
                rank={"NOT_RUN":0,"SKIPPED":1,"BLOCKED":2,"PASSED":3,"FAILED":4,"ERROR":5}
                target["status"]=current if rank.get(current,0)>rank.get(prior,0) else prior
                detail=f'{discipline}: {current} ({result.get("test_name","")})'
                target["actual_result"]="; ".join(x for x in [target.get("actual_result",""),detail] if x)
                target["details"]="; ".join(x for x in [target.get("details",""),detail] if x)
                target["source"]="; ".join(sorted(set([x for x in target.get("source","").split("; ") if x]+[result.get("source","")])))
                target.setdefault("automation_evidence",[]).append({"discipline":discipline,"test_name":result.get("test_name"),"status":current,"duration_s":result.get("duration_s",0),"details":result.get("details","")})
            else:
                # Keep unmatched automation visible without inflating the canonical manual test inventory.
                supplemental_automation.append(result)
    samples=load_jmeter(a.artifacts)
    if samples:
        # Correlate each JMeter sampler to the canonical performance inventory.
        # TC-030 is the aggregate response-code/error check across both samplers.
        by_id = {x.get("test_id"): x for items in by.values() for x in items if x.get("test_id")}
        sampler_cases = {"GET health": "TC-028", "GET products": "TC-029"}
        for label, test_id in sampler_cases.items():
            matched = [x for x in samples if x.get("label") == label]
            target = by_id.get(test_id)
            if target and matched:
                failed = sum(not x["success"] for x in matched)
                target["status"] = "PASSED" if failed == 0 else "FAILED"
                target["actual_result"] = f'{len(matched)} samples; failed={failed}'
                target["details"] = target["actual_result"]
                target["source"] = "JMeter JTL"
        aggregate = by_id.get("TC-030")
        if aggregate:
            failed = sum(not x["success"] for x in samples)
            aggregate["status"] = "PASSED" if failed == 0 else "FAILED"
            aggregate["actual_result"] = f'{len(samples)} total samples; failed={failed}'
            aggregate["details"] = aggregate["actual_result"]
            aggregate["source"] = "JMeter JTL"
    for name in KNOWN:by.setdefault(name,[])
    cases=[x for items in by.values() for x in items]
    suites={name:summary(items) for name,items in by.items()}
    perf=performance_stats(samples)
    metadata={"Project":a.project,"Commit":a.commit,"Build":a.build,"Environment":a.environment,"Generated UTC":datetime.now(timezone.utc).isoformat(),"Artifact directory":str(a.artifacts)}
    charts=make_charts(a.output,suites,perf,samples)
    for name,items in by.items():
        stem="".join(c.lower() if c.isalnum() else "-" for c in name).strip("-")
        pperf=perf if name=="Performance QA" else {}
        psamples=samples if name=="Performance QA" else []
        write_docx(a.output/f"{stem}-report.docx",f"{name} Test Report",items,{name:suites[name]},pperf,psamples,metadata,charts,name)
        write_pdf(a.output/f"{stem}-report.pdf",f"{name} Test Report",items,pperf,psamples,metadata,charts,name)
        write_xlsx(a.output/f"{stem}-report.xlsx",items,{name:suites[name]},pperf,psamples)
    write_docx(a.output/"consolidated-qa-report.docx","Consolidated QA Report",cases,suites,perf,samples,metadata,charts,"Consolidated QA")
    write_pdf(a.output/"consolidated-qa-report.pdf","Consolidated QA Report",cases,perf,samples,metadata,charts,"Consolidated QA")
    write_xlsx(a.output/"consolidated-qa-report.xlsx",cases,suites,perf,samples)
    (a.output/"summary.json").write_text(json.dumps({"metadata":metadata,"suites":suites,"performance":perf,"supplemental_automation_count":len(supplemental_automation)},indent=2),encoding="utf-8")
    (a.output/"supplemental-automation.json").write_text(json.dumps({"description":"Automated test results not mapped to canonical manual test IDs. These records are retained separately and excluded from planned/manual inventory counts.","count":len(supplemental_automation),"tests":supplemental_automation},indent=2),encoding="utf-8")
    write_html(a.output/"index.html",cases,suites,perf,samples,metadata,charts)
    write_downloads(a.output/"downloads.html",suites)
    print(f"Generated {len(list(a.output.iterdir()))} report assets in {a.output}; canonical test cases={len(cases)}; supplemental automation={len(supplemental_automation)}; JMeter samples={len(samples)}")

if __name__=="__main__":main()
