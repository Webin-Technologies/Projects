#!/usr/bin/env python3
"""Generate evidence-based Word, PDF and Excel QA reports from test artifacts."""
from __future__ import annotations
import argparse, csv, json, math, statistics, xml.etree.ElementTree as ET
from collections import defaultdict, Counter
from datetime import datetime, timezone
from pathlib import Path

from docx import Document
from docx.shared import Inches, Pt
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, Reference
from openpyxl.utils import get_column_letter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from reportlab.platypus import Image as PDFImage

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_ARTIFACTS = ROOT / "test-results"
DEFAULT_OUTPUT = ROOT / "reports" / "generated"
KNOWN = ["Playwright", "Selenium", "API Automation", "Database Automation", "Mobile Automation", "Manual QA", "Mobile QA", "Database QA", "Performance QA"]

def classify(path: Path) -> str:
    p = str(path).lower()
    if "playwright" in p: return "Playwright"
    if "selenium" in p: return "Selenium"
    if "api" in p or "restassured" in p or "surefire" in p and "database" not in p and "mobile" not in p: return "API Automation"
    if "database" in p or "jdbc" in p: return "Database Automation"
    if "mobile" in p or "appium" in p: return "Mobile Automation"
    return "Automation"

def load_junit(artifact_dir: Path):
    suites = defaultdict(list)
    for file in artifact_dir.rglob("*.xml"):
        try:
            root = ET.parse(file).getroot()
        except (ET.ParseError, OSError):
            continue
        if root.tag not in ("testsuite", "testsuites"): continue
        nodes = [root] if root.tag == "testsuite" else list(root.iter("testsuite"))
        suite_name = classify(file)
        for node in nodes:
            for case in node.findall("testcase"):
                status, detail = "PASSED", ""
                failure = case.find("failure")
                error = case.find("error")
                skipped = case.find("skipped")
                if failure is not None:
                    status, detail = "FAILED", (failure.get("message") or failure.text or "")[:2000]
                elif error is not None:
                    status, detail = "ERROR", (error.get("message") or error.text or "")[:2000]
                elif skipped is not None:
                    status, detail = "SKIPPED", (skipped.get("message") or "")[:2000]
                suites[suite_name].append({
                    "suite": suite_name, "test_id": case.get("classname", ""),
                    "test_name": case.get("name", "Unnamed test"), "status": status,
                    "duration_s": float(case.get("time", 0) or 0), "details": detail,
                    "source": str(file.relative_to(artifact_dir))
                })
    return suites

def load_manual(artifact_dir: Path):
    suites = defaultdict(list)
    file = artifact_dir / "manual-execution.csv"
    if not file.exists(): return suites
    with file.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            name = row.get("suite") or "Manual QA"
            status = (row.get("status") or "NOT_RUN").strip().upper()
            status = {"PASS": "PASSED", "FAIL": "FAILED"}.get(status, status)
            if status not in {"PASSED","FAILED","BLOCKED","SKIPPED","NOT_RUN"}: status = "NOT_RUN"
            suites[name].append({
                "suite": name, "test_id": row.get("test_id",""),
                "test_name": row.get("test_name") or row.get("test_id") or "Manual test",
                "status": status, "duration_s": 0.0,
                "details": row.get("actual_result",""),
                "defect_id": row.get("defect_id",""),
                "evidence": row.get("evidence",""), "source": "manual-execution.csv"
            })
    return suites

def load_jmeter(artifact_dir: Path):
    rows=[]
    for file in artifact_dir.rglob("*.jtl"):
        try:
            with file.open(encoding="utf-8-sig", newline="") as f:
                sample=f.read(4096)
                if not sample.strip(): continue
                f.seek(0)
                dialect=csv.Sniffer().sniff(sample, delimiters=",\t;")
                for row in csv.DictReader(f, dialect=dialect):
                    def num(*keys):
                        for key in keys:
                            try:
                                if row.get(key) not in (None,""): return float(row[key])
                            except ValueError: pass
                        return 0.0
                    success=(row.get("success","").lower()=="true")
                    rows.append({"label":row.get("label","JMeter sample"),"success":success,
                                 "elapsed":num("elapsed"),"latency":num("Latency","latency"),
                                 "timestamp":num("timeStamp","timestamp"),"code":row.get("responseCode",""),
                                 "source":str(file.relative_to(artifact_dir))})
        except (OSError, csv.Error, UnicodeError):
            continue
    return rows

def summarize(cases):
    c=Counter(x["status"] for x in cases)
    total=len(cases); executed=sum(c[x] for x in ("PASSED","FAILED","ERROR"))
    return {"total":total,"passed":c["PASSED"],"failed":c["FAILED"]+c["ERROR"],
            "skipped":c["SKIPPED"],"blocked":c["BLOCKED"],"not_run":c["NOT_RUN"],
            "executed":executed,"pass_rate":(c["PASSED"]/executed*100 if executed else None),
            "duration_s":sum(x.get("duration_s",0) for x in cases)}

def perf_stats(samples):
    if not samples: return {}
    times=sorted(x["elapsed"] for x in samples)
    def pct(p): return times[min(len(times)-1, max(0, math.ceil(p*len(times))-1))]
    elapsed_s=max((max(x["timestamp"] for x in samples)-min(x["timestamp"] for x in samples))/1000, 0.001)
    return {"samples":len(samples),"success":sum(x["success"] for x in samples),
            "errors":sum(not x["success"] for x in samples),
            "error_rate":sum(not x["success"] for x in samples)/len(samples)*100,
            "avg_ms":statistics.mean(times),"median_ms":statistics.median(times),
            "p90_ms":pct(.90),"p95_ms":pct(.95),"p99_ms":pct(.99),
            "min_ms":min(times),"max_ms":max(times),"throughput_rps":len(samples)/elapsed_s}

def safe_name(name): return "".join(c.lower() if c.isalnum() else "-" for c in name).strip("-")

def write_docx(path, title, cases, perf, metadata, chart_paths=None):
    doc=Document()
    doc.add_heading(title,0)
    doc.add_paragraph("Evidence-based report. Values are derived from supplied test artifacts; missing artifacts are reported as NOT RUN.")
    doc.add_paragraph("Generated: "+datetime.now(timezone.utc).isoformat())
    doc.add_heading("Execution metadata",1)
    for k,v in metadata.items(): doc.add_paragraph(f"{k}: {v}")
    s=summarize(cases)
    doc.add_heading("Execution summary",1)
    doc.add_paragraph(f"Total: {s['total']} | Executed: {s['executed']} | Passed: {s['passed']} | Failed: {s['failed']} | Skipped: {s['skipped']} | Blocked: {s['blocked']} | Not run: {s['not_run']}")
    doc.add_paragraph("Pass rate: "+(f"{s['pass_rate']:.2f}%" if s["pass_rate"] is not None else "N/A — no executed tests"))
    if perf:
        doc.add_heading("Performance metrics (JMeter)",1)
        for k,v in perf.items(): doc.add_paragraph(f"{k}: {v:.2f}" if isinstance(v,float) else f"{k}: {v}")
    if chart_paths and chart_paths.get("summary"):
        doc.add_heading("Execution charts",1)
        doc.add_picture(str(chart_paths["summary"]), width=Inches(6.2))
    if chart_paths and chart_paths.get("performance") and perf:
        doc.add_picture(str(chart_paths["performance"]), width=Inches(6.2))
    doc.add_heading("Test case details",1)
    table=doc.add_table(rows=1, cols=5); table.style="Light Shading Accent 1"
    for cell,text in zip(table.rows[0].cells,["Suite","Test","Status","Duration (s)","Details / Evidence"]): cell.text=text
    for x in cases:
        cells=table.add_row().cells
        vals=[x.get("suite",""),x.get("test_name",""),x.get("status",""),f"{x.get('duration_s',0):.3f}",(x.get("details") or x.get("evidence") or x.get("defect_id") or x.get("source",""))[:500]]
        for cell,val in zip(cells,vals): cell.text=str(val)
    doc.add_heading("Interpretation and limitations",1)
    doc.add_paragraph("A missing suite artifact is not a pass. Performance numbers describe only the JTL workload and environment used; they are not an SLA or production capacity claim. Attach device, browser, OS, build and environment metadata when available.")
    doc.save(path)

def write_pdf(path, title, cases, perf, metadata, chart_paths=None):
    styles=getSampleStyleSheet()
    story=[Paragraph(title,styles["Title"]),Paragraph("Evidence-based report; missing artifacts are NOT RUN.",styles["Normal"]),Spacer(1,10),
           Paragraph("Generated: "+datetime.now(timezone.utc).isoformat(),styles["Normal"]),Paragraph("Execution metadata",styles["Heading2"])]
    for k,v in metadata.items(): story.append(Paragraph(f"{k}: {v}",styles["BodyText"]))
    s=summarize(cases)
    story += [Paragraph("Execution summary",styles["Heading2"]),
      Paragraph(f"Total {s['total']} | Executed {s['executed']} | Passed {s['passed']} | Failed {s['failed']} | Skipped {s['skipped']} | Blocked {s['blocked']} | Not run {s['not_run']}",styles["BodyText"]),
      Paragraph("Pass rate: "+(f"{s['pass_rate']:.2f}%" if s["pass_rate"] is not None else "N/A — no executed tests"),styles["BodyText"])]
    if perf:
        story.append(Paragraph("Performance metrics (JMeter)",styles["Heading2"]))
        for k,v in perf.items(): story.append(Paragraph(f"{k}: {v:.2f}" if isinstance(v,float) else f"{k}: {v}",styles["BodyText"]))
    if chart_paths and chart_paths.get("summary"):
        story += [Paragraph("Execution charts",styles["Heading2"]), PDFImage(str(chart_paths["summary"]),width=420,height=220)]
    if chart_paths and chart_paths.get("performance") and perf:
        story.append(PDFImage(str(chart_paths["performance"]),width=420,height=220))
    story.append(Paragraph("Test case details",styles["Heading2"]))
    data=[["Suite","Test","Status","Duration s","Details / Evidence"]]
    for x in cases: data.append([x.get("suite",""),x.get("test_name",""),x.get("status",""),f"{x.get('duration_s',0):.3f}",(x.get("details") or x.get("evidence") or x.get("source",""))[:180]])
    tbl=Table(data,repeatRows=1,colWidths=[75,125,55,50,210])
    tbl.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor("#17365D")),("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.25,colors.grey),("FONTSIZE",(0,0),(-1,-1),7),("VALIGN",(0,0),(-1,-1),"TOP"),("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#EEF3F8")])]))
    story.append(tbl)
    story += [Spacer(1,10),Paragraph("Interpretation and limitations",styles["Heading2"]),Paragraph("A missing suite artifact is not a pass. Performance numbers describe only the JTL workload and environment used; they are not an SLA or production capacity claim.",styles["BodyText"])]
    SimpleDocTemplate(str(path),pagesize=landscape(A4),rightMargin=24,leftMargin=24,topMargin=24,bottomMargin=24).build(story)

def write_xlsx(path, cases, perf, suite_summaries):
    wb=Workbook(); ws=wb.active; ws.title="Summary"
    ws.append(["Suite","Total","Executed","Passed","Failed","Skipped","Blocked","Not run","Pass rate %","Duration s"])
    for name,summary in suite_summaries.items():
        ws.append([name,summary["total"],summary["executed"],summary["passed"],summary["failed"],summary["skipped"],summary["blocked"],summary["not_run"],round(summary["pass_rate"],2) if summary["pass_rate"] is not None else None,round(summary["duration_s"],3)])
    ws.freeze_panes="A2"; ws.auto_filter.ref=ws.dimensions
    for cell in ws[1]:
        cell.font=Font(bold=True,color="FFFFFF"); cell.fill=PatternFill("solid",fgColor="17365D")
    chart=BarChart(); chart.title="Passed vs Failed by suite"; chart.y_axis.title="Test count"; chart.x_axis.title="Suite"
    if ws.max_row>1:
        chart.add_data(Reference(ws,min_col=5,max_col=5,min_row=1,max_row=ws.max_row),titles_from_data=True)
        chart.add_data(Reference(ws,min_col=4,max_col=4,min_row=1,max_row=ws.max_row),titles_from_data=True)
        chart.set_categories(Reference(ws,min_col=1,min_row=2,max_row=ws.max_row)); chart.height=8; chart.width=16; ws.add_chart(chart,"L2")
    detail=wb.create_sheet("Test Details")
    detail.append(["Suite","Test ID / Class","Test Name","Status","Duration seconds","Details","Defect ID","Evidence","Source"])
    for x in cases: detail.append([x.get("suite"),x.get("test_id"),x.get("test_name"),x.get("status"),x.get("duration_s",0),x.get("details"),x.get("defect_id"),x.get("evidence"),x.get("source")])
    detail.freeze_panes="A2"; detail.auto_filter.ref=detail.dimensions
    for cell in detail[1]: cell.font=Font(bold=True,color="FFFFFF"); cell.fill=PatternFill("solid",fgColor="17365D")
    perfws=wb.create_sheet("Performance")
    perfws.append(["Metric","Value","Unit"])
    units={"samples":"samples","success":"samples","errors":"samples","error_rate":"%","avg_ms":"ms","median_ms":"ms","p90_ms":"ms","p95_ms":"ms","p99_ms":"ms","min_ms":"ms","max_ms":"ms","throughput_rps":"requests/sec"}
    for k,v in perf.items(): perfws.append([k,round(v,3) if isinstance(v,float) else v,units.get(k,"")])
    if perf:
        pchart=BarChart(); pchart.title="JMeter response-time distribution"; pchart.y_axis.title="Milliseconds"
        pchart.add_data(Reference(perfws,min_col=2,min_row=2,max_row=perfws.max_row),titles_from_data=False)
        pchart.set_categories(Reference(perfws,min_col=1,min_row=2,max_row=perfws.max_row))
        pchart.height=8; pchart.width=14; perfws.add_chart(pchart,"E2")
    for sheet in wb.worksheets:
        for col in sheet.columns:
            letter=get_column_letter(col[0].column)
            sheet.column_dimensions[letter].width=min(max(max(len(str(c.value or "")) for c in col)+2,12),55)
        sheet.sheet_view.showGridLines=False
    wb.save(path)

def build_charts(output, summaries, perf):
    paths={}
    names=list(summaries.keys())
    if names:
        fig,ax=plt.subplots(figsize=(10,4))
        passed=[summaries[n]["passed"] for n in names]
        failed=[summaries[n]["failed"] for n in names]
        ax.bar(names,passed,label="Passed")
        ax.bar(names,failed,bottom=passed,label="Failed")
        ax.set_ylabel("Test cases"); ax.set_title("Execution summary by suite")
        ax.tick_params(axis="x",rotation=25); ax.legend(); fig.tight_layout()
        paths["summary"]=output/"execution-summary.png"; fig.savefig(paths["summary"],dpi=140); plt.close(fig)
    if perf:
        labels=["Average","Median","P90","P95","P99","Maximum"]
        values=[perf[k] for k in ("avg_ms","median_ms","p90_ms","p95_ms","p99_ms","max_ms")]
        fig,ax=plt.subplots(figsize=(8,3.5))
        ax.bar(labels,values); ax.set_ylabel("Milliseconds"); ax.set_title("JMeter response-time distribution")
        fig.tight_layout(); paths["performance"]=output/"performance-latency.png"
        fig.savefig(paths["performance"],dpi=140); plt.close(fig)
    return paths

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--artifacts",type=Path,default=DEFAULT_ARTIFACTS)
    parser.add_argument("--output",type=Path,default=DEFAULT_OUTPUT)
    parser.add_argument("--commit",default="unknown")
    parser.add_argument("--environment",default="not supplied")
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    by_suite=load_junit(args.artifacts)
    manual=load_manual(args.artifacts)
    for name,items in manual.items(): by_suite[name].extend(items)
    jmeter=load_jmeter(args.artifacts); perf=perf_stats(jmeter)
    for name in KNOWN: by_suite.setdefault(name,[])
    all_cases=[x for values in by_suite.values() for x in values]
    metadata={"Commit":args.commit,"Environment":args.environment,"Artifact directory":str(args.artifacts)}
    summaries={name:summarize(items) for name,items in by_suite.items()}
    charts=build_charts(args.output,summaries,perf)
    for name,items in by_suite.items():
        stem=safe_name(name)
        write_docx(args.output/f"{stem}-report.docx",f"{name} Test Report",items,perf if name in ("Performance","Performance QA") else {},metadata,charts)
        write_pdf(args.output/f"{stem}-report.pdf",f"{name} Test Report",items,perf if name in ("Performance","Performance QA") else {},metadata,charts)
        write_xlsx(args.output/f"{stem}-report.xlsx",items,perf if name in ("Performance","Performance QA") else {},{name:summarize(items)})
    write_docx(args.output/"consolidated-qa-report.docx","Webin QA Demo — Consolidated QA Report",all_cases,perf,metadata,charts)
    write_pdf(args.output/"consolidated-qa-report.pdf","Webin QA Demo — Consolidated QA Report",all_cases,perf,metadata,charts)
    write_xlsx(args.output/"consolidated-qa-report.xlsx",all_cases,perf,summaries)
    (args.output/"summary.json").write_text(json.dumps({"metadata":metadata,"suites":summaries,"performance":perf},indent=2),encoding="utf-8")
    print(f"Reports generated in {args.output}")
    print(f"Test cases collected: {len(all_cases)}; JMeter samples: {len(jmeter)}")

if __name__=="__main__": main()
