from __future__ import annotations
import argparse, json, re
from pathlib import Path
from ai_client import complete

STOP = {"the","and","for","with","from","that","this","you","your","are","our","will","have","has","who","what","how","into","their","about","using","use","work","working","years","year"}

def terms(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-zA-Z][a-zA-Z0-9+#.-]{1,}", text.lower()) if w not in STOP}

def match_resume(resume: str, job: str) -> dict:
    cv, jd = terms(resume), terms(job)
    matched, missing = sorted(cv & jd), sorted(jd - cv)
    evidence = {term: next((line.strip() for line in resume.splitlines() if term in line.lower()), "") for term in matched}
    return {
        "score_percent": round(100 * len(matched) / len(jd), 1) if jd else 0.0,
        "job_terms": len(jd), "matched_terms": matched, "missing_terms": missing,
        "evidence": evidence,
        "note": "Keyword coverage is a rough screening aid; it does not measure candidate ability."
    }

def ai_improvements(resume: str, job: str) -> str:
    prompt = ("Compare the CV to the role. Suggest at most five truthful edits. Never invent employers, degrees, tools, metrics, or experience. Quote the CV evidence supporting each suggestion and label gaps that need real evidence.\n\nCV:\n" + resume + "\n\nJOB:\n" + job)
    return complete(prompt, "You are a careful CV editor. Do not fabricate qualifications.")

def main():
    p = argparse.ArgumentParser(description="Compare a CV with a job description")
    s = p.add_subparsers(dest="cmd", required=True)
    m = s.add_parser("match"); m.add_argument("resume"); m.add_argument("job")
    i = s.add_parser("improve"); i.add_argument("resume"); i.add_argument("job"); i.add_argument("--ai", action="store_true")
    a = p.parse_args()
    resume, job = Path(a.resume).read_text(), Path(a.job).read_text()
    if a.cmd == "match":
        print(json.dumps(match_resume(resume, job), indent=2))
    else:
        if not a.ai: p.error("Use --ai to request LLM rewrite suggestions")
        print(ai_improvements(resume, job))

if __name__ == "__main__":
    main()
