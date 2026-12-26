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
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, Image as PDFImage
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
            out[suite].append({"suite":suite,"test_id":row.get("test_id",""),"test_name":row.get("test_name") or row.get("test_id","Manual test"),"status":status_of(row.get("status")),"duration_s":0.0,"details":row.get("actual_result",""),"defect_id":row.get("defect_id",""),"evidence":row.get("evidence",""),"source":"manual-execution.csv","environment":row.get("environment",""),"build":row.get("build","")})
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
    d=Document(); sec=d.sections[0]; sec.top_margin=Inches(.55); sec.bottom_margin=Inches(.55)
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
    data=[["Suite","Test ID","Test","Status","Seconds","Defect","Evidence"]]+[[x.get("suite",""),x.get("test_id",""),x.get("test_name","")[:60],x["status"],f'{x.get("duration_s",0):.2f}',x.get("defect_id",""),x.get("evidence","")] for x in cases]
    story.append(Table(data,repeatRows=1,colWidths=[75,55,190,55,45,55,75],style=TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17365D")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.3,colors.grey),("FONTSIZE",(0,0),(-1,-1),7),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#EEF3F8")])])))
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
    for x in samples:raw.append([x["label"],x["success"],x["elapsed_ms"],x["latency_ms"],x["timestamp_ms"],x["response_code"],x["thread"],x["source"]])
    for sh in w.worksheets:
        sh.freeze_panes="A2"
        if sh.max_row>1:sh.auto_filter.ref=sh.dimensions
        for c in sh[1]:c.font=Font(bold=True,color="FFFFFF");c.fill=PatternFill("solid",fgColor="17365D")
        for col in sh.columns:
            letter=get_column_letter(col[0].column);sh.column_dimensions[letter].width=min(48,max(12,max(len(str(c.value or "")) for c in col)+2))
        sh.sheet_view.showGridLines=False
    w.save(path)

def main():
    p=argparse.ArgumentParser();p.add_argument("--artifacts",type=Path,default=DEFAULT_ARTIFACTS);p.add_argument("--output",type=Path,default=DEFAULT_OUTPUT);p.add_argument("--commit",default="unknown");p.add_argument("--environment",default="not supplied");p.add_argument("--build",default="not supplied");p.add_argument("--project",default="Webin QA Demo");a=p.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    by=load_junit(a.artifacts)
    for name,items in load_manual(a.artifacts).items():by[name].extend(items)
    samples=load_jmeter(a.artifacts)
    if samples:
        by["Performance QA"]=[{"suite":"Performance QA","test_id":"JMETER","test_name":"JMeter sample aggregate","status":"PASSED" if all(x["success"] for x in samples) else "FAILED","duration_s":0,"details":f'{len(samples)} samples; failed={sum(not x["success"] for x in samples)}',"source":"JTL"}]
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
    (a.output/"summary.json").write_text(json.dumps({"metadata":metadata,"suites":suites,"performance":perf},indent=2),encoding="utf-8")
    print(f"Generated {len(list(a.output.iterdir()))} report assets in {a.output}; test cases={len(cases)}; JMeter samples={len(samples)}")

if __name__=="__main__":main()
