# Resume Builder Kit

A no-LaTeX-experience-required kit for turning your **CAR statements** (Context-Action-Result stories) into an **ATS-optimized resume and matching cover letter**, tailored to a specific job description.

You write the achievement stories. The kit gives you a polished LaTeX template, a step-by-step runbook, a worked example, and an optional Python script that scores how well your resume matches the JD.

**No software install needed for the resume itself** — you compile on [Overleaf](https://overleaf.com) in your browser, for free.

## Quick start

1. Read [`00_START_HERE.md`](00_START_HERE.md) — the runbook (15-min read).
2. Fill in your achievements in [`01_CAR_STATEMENTS_TEMPLATE.csv`](01_CAR_STATEMENTS_TEMPLATE.csv).
3. Paste [`02_RESUME_TEMPLATE.tex`](02_RESUME_TEMPLATE.tex) into a blank Overleaf project. Replace the `<<PLACEHOLDER>>` markers with your content.
4. *(Optional)* Use [`03_COVER_LETTER_TEMPLATE.tex`](03_COVER_LETTER_TEMPLATE.tex) for a matching cover letter.
5. *(Optional)* Run [`04_ats_check.py`](04_ats_check.py) against your `.tex` and the JD's keywords.
6. Look at [`05_EXAMPLE_FILLED_RESUME.tex`](05_EXAMPLE_FILLED_RESUME.tex) (a fictional persona) to see what a finished resume should look like.

The single hardest step is rewriting a CAR statement into a punchy bullet — that's covered in detail in [`06_CAR_TO_BULLET_CHEAT_SHEET.md`](06_CAR_TO_BULLET_CHEAT_SHEET.md) (also available as `.docx`).

## What's in this kit

| File | Purpose |
|---|---|
| `00_START_HERE.md` | The full runbook (read this first) |
| `01_CAR_STATEMENTS_TEMPLATE.csv` | CSV format for your achievement stories |
| `02_RESUME_TEMPLATE.tex` | Resume LaTeX with `<<PLACEHOLDER>>` markers |
| `03_COVER_LETTER_TEMPLATE.tex` | Matching cover letter LaTeX |
| `04_ats_check.py` | Python keyword scorer for your resume vs. a JD |
| `05_EXAMPLE_FILLED_RESUME.tex` | Worked example (fictional persona) |
| `06_CAR_TO_BULLET_CHEAT_SHEET.md` | One-page reference for the CAR-to-bullet translation |
| `06_CAR_TO_BULLET_CHEAT_SHEET.docx` | Same cheat sheet as a Word document |

## What this kit does

- Produces a **single-column, sans-serif, no-images** resume that real ATS parsers (Greenhouse, Lever, Workday, Ashby) can read cleanly.
- Forces you to **read the JD first and tailor**, rather than send the same generic resume to every role.
- Gives you a **reproducible keyword scorer** so you can check your match before sending, not after the rejection email.
- Keeps your **resume and cover letter visually consistent** (matching header design).

## What this kit deliberately does *not* do

- It does not write your bullets for you. The CAR-to-bullet translation has to come from you — anyone can spot AI-generated resume language now.
- It does not replace your LinkedIn. Recruiters cross-check. Use this kit to produce a tailored resume; keep LinkedIn current as the canonical record.
- It is not a guarantee. A great resume gets you to the interview. Everything after that is on you.

## License

MIT. Use it, fork it, share it. No warranty.

## Contributing

Issues and PRs welcome — especially:
- New JD-to-keyword mapping examples in `04_ats_check.py`
- Alternative resume layouts (single-column safe only)
- Translations of the runbook
