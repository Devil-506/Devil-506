"""Treat advisory findings separately from failures to complete a scan."""
import json, os
from pathlib import Path

def summarize(kind, path):
    try:
        report=json.loads(path.read_text())
        code=int(path.with_suffix(".exit").read_text().strip())
        if code not in (0,1):
            raise ValueError("scanner exited unexpectedly")
        if kind=="npm":
            totals=report["metadata"]["vulnerabilities"]
            if "error" in report or not isinstance(totals.get("total"),int):
                raise ValueError("missing advisory metadata")
            return {"status":"findings" if totals["total"] else "clean", "severity":totals}
        deps=report["dependencies"]
        skipped=[d["name"] for d in deps if "skip_reason" in d]
        findings=[{"package":d["name"],"version":d.get("version"),"advisories":[{"id":v["id"],"fix_versions":v.get("fix_versions",[])} for v in d.get("vulns",[])]} for d in deps if d.get("vulns")]
        return {"status":"incomplete" if skipped else "findings" if findings else "clean","packages":len(deps),"skipped":skipped,"findings":findings,"advisory_count":sum(len(d["advisories"]) for d in findings)}
    except (ValueError,KeyError,TypeError,OSError) as exc:
        return {"status":"incomplete","reason":str(exc)}

def main():
    folder=Path("evidence")
    folder.mkdir(exist_ok=True)
    kind=os.environ["AUDIT_KIND"]
    names=["all","runtime"] if kind=="npm" else ["all"]
    result={"target":os.environ["AUDIT_ID"],"revision":os.environ["AUDIT_REF"],"scanner":kind,
            "scans":{name:summarize(kind,folder/(name+".json")) for name in names}}
    rendered=json.dumps(result,indent=2)
    (folder/"summary.json").write_text(rendered+"\n")
    print(rendered)
    with open(os.environ["GITHUB_STEP_SUMMARY"],"a") as handle:
        handle.write("### Dependency scan (advisories, not exploitation)\n\n```json\n"+rendered+"\n```\n")
    # Findings remain visible as evidence without conflating them with tool failures.
    if any(v["status"]=="incomplete" for v in result["scans"].values()):
        raise SystemExit(2)

if __name__=="__main__":main()
