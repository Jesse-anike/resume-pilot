# RESUMEPILOT

Job-description matching and evidence-based CV improvement assistant.

ResumePilot helps job seekers compare a CV with a job description, see relevant skills already demonstrated, identify missing terms, and prepare focused improvement notes. It avoids inventing experience: recommendations must be grounded in the supplied CV.

## What it does
- Scores keyword coverage against a job description using transparent weighting.
- Separates matched skills from missing terms.
- Produces evidence excerpts from the CV for matched terms.
- Can optionally ask an OpenAI-compatible LLM to suggest truthful rewrites without adding unsupported claims.

## Run
```bash
python -m unittest discover -s tests -v
python main.py match samples/resume.txt samples/job_description.txt
python main.py improve samples/resume.txt samples/job_description.txt --ai
```

Set `AI_API_KEY`, optionally `AI_API_BASE_URL` and `AI_MODEL`, to use AI rewrite suggestions. The scoring mode is offline and needs only Python 3.10+. This is a decision-support tool, not a hiring decision system.

Author: Anike-Moses Melie Jesse. MIT License.
