# Resume Builder Kit — Start Here

A no-LaTeX-experience-required runbook for turning your **CAR statements** (Context-Action-Result stories) into an **ATS-optimized resume and cover letter**, tailored to a specific job description.

You will paste a LaTeX template into Overleaf (free, browser-based), fill in your details, tailor the language to the JD you're applying to, and download a polished PDF. No software install required for the resume itself. An optional Python script scores how well your resume matches the JD by keywords.

---

## What you need before you start

1. **A job description (JD)** you want to apply for. Save it as plain text — copy the whole posting into a text file.
2. **Your CAR statements** in CSV format. (Open `01_CAR_STATEMENTS_TEMPLATE.csv` to see the format.) If you don't have them yet, write 3-5 stories per role you've held using the Context-Action-Result structure.
3. **Your LinkedIn profile as a PDF.** This is your source of truth for job titles, dates, and education. On LinkedIn: click your photo → View Profile → "More" button → "Save to PDF."
4. **Your contact details:** name, location, email, phone, LinkedIn URL.
5. **An Overleaf account** (free): [overleaf.com](https://overleaf.com). Sign up with email or Google.
6. *(Optional)* **Python 3** installed locally, if you want to run the ATS keyword scorer. Skip if you don't have it — your resume will still work.

---

## What's in this kit

| File | What it's for |
|---|---|
| `00_START_HERE.md` | This runbook |
| `01_CAR_STATEMENTS_TEMPLATE.csv` | Where you write your achievement stories |
| `02_RESUME_TEMPLATE.tex` | Paste this into Overleaf, then fill in your details |
| `03_COVER_LETTER_TEMPLATE.tex` | Optional matching cover letter |
| `04_ats_check.py` | Optional Python script that scores your resume against a JD |
| `05_EXAMPLE_FILLED_RESUME.tex` | A completed (fictional) resume so you can see how it looks finished |
| `06_CAR_TO_BULLET_CHEAT_SHEET.md` | One-page reference for the hardest step: turning CAR statements into resume bullets. Also available as `.docx`. |

---

## The big picture (10 minutes to read, 2-3 hours to do well)

```
Your CAR statements + LinkedIn PDF + JD
                |
                v
   1. Read the JD twice, list its keywords
                |
                v
   2. Pick the CARs that best prove those keywords
                |
                v
   3. Rewrite each CAR as a 1-line resume bullet
                |
                v
   4. Paste template into Overleaf, fill in details
                |
                v
   5. Write tagline + summary + competencies tailored to JD
                |
                v
   6. (Optional) Run ATS scorer, iterate keywords
                |
                v
   7. Compile in Overleaf, download PDF, send
```

---

## Step-by-step

### Step 1 — Read the JD twice and pull the keywords

Open the JD in a text editor. Read it once for the gist, then a second time with a highlighter. Pull out:

- **Required experience** — *"3-6 years in a full-cycle AE role"*
- **Must-have skills / tools** — *"HubSpot CRM, LinkedIn Sales Navigator, ZoomInfo, Apollo"*
- **Domain / segment language** — *"SMB / Commercial," "US and Canada," "regulated industries"*
- **Methodology / behavior** — *"self-source pipeline," "structured discovery," "fast-close motion"*
- **Soft signals** — *"high-ownership mindset," "tight-knit team culture"*

Write these into a simple list. You'll use them in three places: your summary, your core competencies, and inside your bullets.

> **The single biggest mistake** at this stage is writing the resume from your CAR file first and then "checking the JD." Do the JD first, then mine the CAR file for matching proof.

### Step 2 — Pick the CARs that prove the JD keywords

Open `01_CAR_STATEMENTS_TEMPLATE.csv` (or your own CAR file) and look at each row. For each JD keyword, pick the 1-2 CARs that are the strongest, most quantified proof.

If the JD says *"closed complex deals,"* pick the CAR where you closed a six-figure deal with multiple stakeholders.
If the JD says *"built territory from zero,"* pick the CAR where you opened a new region.

Not every CAR needs to make the cut. A 6-bullet role with 6 strong bullets beats a 10-bullet role with 4 filler ones.

### Step 3 — Rewrite each chosen CAR as a 1-line resume bullet

The CAR format you wrote ("In [context], I did [action], resulting in [result]") is not a resume bullet. It's the **source material** for one. The translation:

| What the CAR says | What the bullet says |
|---|---|
| Written in first person ("I did X") | No personal pronoun — start with the action verb |
| Context-Action-Result narrative | Action + scope/scale + result-with-number |
| 2-4 sentences | 1 sentence, ideally ≤ 25 words |
| Past tense, polite | Active voice, punchy |

**Example transformation (real, from this kit's example resume):**

> CAR: *"In my first year at PublishStack, I built the SEA region from ground up along with owning the full India market sales, owning end-to-end sales across multiple countries, resulting in first market entry and strategic account wins across Mongolia, Singapore, Malaysia, Nepal, and the Philippines."*

> Bullet: *"Built the Southeast Asia region from zero, owning end-to-end sales across Mongolia, Singapore, Malaysia, Nepal, and the Philippines."*

The bullet drops "I," drops "in my first year" (the dates are in the role header), drops "resulting in first market entry" (implied by "from zero"), and keeps the specifics that prove scope.

**The bullet formula:**

> `[Action verb] [what you did, with specifics and scale], [quantified result or proof].`

Strong action verbs for sales: *built, closed, delivered, owned, won, drove, generated, sourced, scaled, opened, ramped, hit, exceeded, sold.*
Weak: *responsible for, helped, worked on, was involved in.*

### Step 4 — Paste template into Overleaf, fill in your details

1. Go to [overleaf.com](https://overleaf.com) and sign in.
2. Click **New Project → Blank Project**. Name it `YourName_CompanyName_Resume`.
3. Delete the default text in the editor.
4. Open `02_RESUME_TEMPLATE.tex` from this kit in any text editor, copy the whole file, and paste it into Overleaf's editor.
5. Click **Menu → Settings → Compiler → pdfLaTeX** (it's usually the default).
6. Click **Recompile** (top right). You should see a sample PDF on the right.
7. Now find every `<<PLACEHOLDER>>` in the template and replace it with your real content. Recompile after each section to make sure nothing breaks.

**Special LaTeX characters you must escape with a backslash:**

| Character | Type as |
|---|---|
| `&` | `\&` |
| `$` | `\$` |
| `%` | `\%` |
| `#` | `\#` |
| `_` | `\_` |

Example: write `R\&D` not `R&D`. Write `\$120K` not `$120K`. If the PDF fails to compile, this is the most common cause — look for an unescaped special character in your latest edit.

### Step 5 — Write the tagline, summary, and core competencies (tailored to the JD)

These three pieces sit at the top of the resume and they decide whether the recruiter reads further. Write them **last** (after your experience bullets are in), because you need to know what proof you have before you make claims.

**Tagline (under your name)** — 3 short phrases separated by dots. Pick what *the JD* values most.

> *"Account Executive · Full-Cycle SMB B2B SaaS Closer · US & APAC Hunter"*

**Summary (4-7 lines)** — Open with your years and segment, lead with the strongest quantified result, name the markets/products you've sold, and close with one sentence on availability/location. Mirror the JD's language without copy-pasting it.

> *"Full-cycle Account Executive with 6+ years closing B2B SaaS into SMB, Commercial, and mid-market accounts across the United States, the Middle East, and Southeast Asia. Currently selling group health insurance at Healthcover, where I delivered 3.25x of quota in my first full quarter..."*

**Core competencies (12-14 items)** — Use the 2-column grid in the template. Each item should be 2-5 words. Pick items the JD explicitly named.

### Step 6 — Run the ATS scorer (optional but recommended)

If you have Python installed:

1. Save your resume `.tex` from Overleaf locally (Menu → Download → Source).
2. Open `04_ats_check.py` in any text editor.
3. Find the `KEYWORD_GROUPS` section near the top. **Replace** the example groups with keywords from *your* JD. Each entry is `(label, weight, [synonyms])`. Weight 3 = must-have, 2 = important, 1 = nice-to-have.
4. From the command line: `python3 04_ats_check.py your_resume.tex`
5. You'll see a percentage score and a list of matched vs. missing keywords.

Target: **90%+** keyword match. If you're missing keywords, weave them into your summary, bullets, or skills section *only where they're honestly true*.

### Step 7 — Optional: write the cover letter

If the role wants a cover letter (or you have a specific story that helps your case), use `03_COVER_LETTER_TEMPLATE.tex`. The structure:

- **Paragraph 1 — Hook.** *"This role is exactly the profile I have been becoming."* Mirror the JD's phrasing.
- **Paragraph 2 — Proof.** Your strongest recent quantified result.
- **Paragraph 3 — Depth.** Your career arc / range of experience.
- **Paragraph 4 — Honesty.** Name the one gap and explain how you'll close it.

Keep it to one page. Don't repeat the resume; complement it.

### Step 8 — Final checklist before sending

- [ ] **Spell-check** name, company name, role title, and dates first.
- [ ] **Match LinkedIn:** every company name, title, and date must match your LinkedIn exactly. Recruiters cross-check.
- [ ] **No em or en dashes in prose.** Use commas, parens, or colons. ATS parsers occasionally misread them, and some recruiters find them affected.
- [ ] **No personal pronouns** ("I", "my") in resume bullets.
- [ ] **Reverse-chronological** roles (newest first).
- [ ] **One page if 0-5 years experience, two pages if 5+.** Don't pad.
- [ ] **No images, headshots, charts, or colored backgrounds.** ATS strips them and they distract.
- [ ] **File name:** `Firstname_Lastname_CompanyName_RoleTitle_Resume.pdf`.
- [ ] **Test:** Open the PDF, hit Ctrl-A (Cmd-A on Mac), then Ctrl-C, then paste into a text editor. If your text comes out garbled, the ATS will see it the same way — fix it.

---

## The CAR-to-bullet cheat sheet

Cut these from your CAR rows when writing the bullet:

- *"I" / "my" / "we"* — drop
- *"In my first year at X..."* — drop, dates are in the role header
- *"resulting in"* — drop, just state the result with a comma
- *"successfully" / "effectively"* — drop, the verb does the work
- *"various / multiple / several"* — replace with the actual number
- *"helped / assisted / supported"* — replace with what you actually did

Add these when writing the bullet:

- **A number.** Revenue, percentage, count of accounts, time-to-close, multiplier of quota. Without a number, the bullet has no weight.
- **A scope marker.** Region, segment, deal size, team size. "Built the Southeast Asia region" beats "Built a region."
- **A JD-relevant verb or term.** If the JD says *"self-sourced pipeline,"* use those exact words in the bullet where they're true.

---

## ATS scoring — what the script does

The script reads your resume `.tex`, strips out LaTeX commands, lowercases everything, and checks whether each keyword group has at least one synonym present. The score is a weighted percentage.

This is a proxy, not the real ATS at the company. Real ATSes (Greenhouse, Lever, Workday, Ashby) all behave slightly differently. But every real ATS does keyword matching at some level, so a high score here is a useful signal that the literal terms from the JD are physically present in your resume.

A 100% score does **not** mean you'll get the interview. A 50% score does mean you should probably rework before sending.

---

## Common mistakes

| Mistake | Why it hurts |
|---|---|
| Writing the resume before reading the JD | You end up with a generic resume that scores low against every specific role |
| Using your CAR sentences verbatim | They're written in narrative form, not bullet form |
| Adding fake keywords / claiming tools you haven't used | Fails at the technical interview, or worse, the reference check |
| Titles or dates that don't match LinkedIn | Recruiters check. This kills credibility instantly |
| Multi-column layouts in the body (multicols package, fancy two-column resumes) | Many ATS parsers garble the order. Single-column is safest |
| Headshots, logos, charts, icons | ATS strips images; recruiters are trained to discount them |
| Em/en dashes in prose | Some ATS parsers turn them into weird characters; recruiters split on whether they look professional |
| Bullets that don't contain numbers | "Built strong relationships" tells the recruiter nothing |
| Two-page resume with 1.5 pages filled and 0.5 page empty | Either tighten to 1 page or add the content that justifies 2 |
| Cover letter that repeats the resume | Wastes the one chance you have to add context |

---

## Troubleshooting

**Overleaf says "Compile failed."** Click the **Logs and output files** button (next to Recompile) and scroll for the first red error. It's almost always (a) an unescaped `&`, `$`, `%`, `#`, or `_`, or (b) a mismatched `{` or `}` from a copy-paste.

**My resume is 1.5 pages and looks weird.** Either trim until it's a clean 1 page, or add more content (richer bullets, an extra role) to fill 2 clean pages. Half-empty pages look unfinished.

**My resume is 2.2 pages and won't fit.** Drop your oldest role to a 1-line summary, trim adjectives, shorten bullets to one line each. The example resume (`05_EXAMPLE_FILLED_RESUME.tex`) has 6.5 years of experience on 2 clean pages — use it as a calibration point.

**The PDF looks fine but the ATS score is 60%.** You're missing keywords. Read the JD again with the scorer's "Missing" list next to it, then add the missing terms into your summary or bullets *only where honestly true*.

**I don't have all the JD keywords because I don't have all the experience.** That's the right reason to score 70% instead of 95%. Don't fake it. Aim for the keywords that are honestly present in your work, and own the gap in the cover letter.

---

## What this kit deliberately does *not* do

- **It does not write your bullets for you.** Tools that do this produce generic, suspiciously-similar resumes that screen worse, not better. The CAR-to-bullet translation has to come from you.
- **It does not handle non-English resumes** out of the box. You can swap the language, but the templates assume English left-to-right.
- **It does not replace LinkedIn.** Recruiters cross-check. Use this kit to produce a *tailored* resume; keep your LinkedIn current and accurate as the canonical record.
- **It is not a guarantee.** A great resume gets you to the interview. Everything after that is on you.

Good luck.
