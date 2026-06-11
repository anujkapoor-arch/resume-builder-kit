#!/usr/bin/env python3
"""
ATS keyword scorer for the resume you built with this kit.

WHAT IT DOES
------------
Reads your resume .tex file, strips out the LaTeX commands, and checks
whether the keywords from the JD you are applying to are physically present
in the text. Outputs a weighted percentage score plus a list of matched
and missing keywords.

HOW TO USE
----------
1. Download your .tex from Overleaf (Menu -> Download -> Source) and save
   it somewhere on your computer. Let's call it `my_resume.tex`.

2. EDIT the KEYWORD_GROUPS section below to match YOUR JD. Each entry is
   (label, weight, [synonyms]). Weight 3 = must-have, 2 = important,
   1 = nice-to-have.

3. Open a terminal in the folder where this script and your resume live, run:

       python3 04_ats_check.py my_resume.tex

4. Read the output. Target a 90%+ keyword match. Anything in the "Missing"
   list is a keyword the JD asked for that does not appear in your resume.
   Add those terms into your summary or bullets ONLY where honestly true.

REQUIREMENTS
------------
Just Python 3. No pip installs.

LIMITATIONS
-----------
This is a proxy, not the real ATS at the company. A high score does not
guarantee an interview; a low score is a strong signal to rework before
sending.
"""
import re
import sys

# =====================================================================
# EDIT THIS SECTION FOR EVERY NEW JOB DESCRIPTION YOU APPLY TO.
#
# Each tuple is (label, weight, [list of synonyms / substrings to match]).
# Matching is case-insensitive substring matching, so use lowercase and
# include common variations (e.g. "c-level", "c level", "cxo").
#
# Pull the keywords directly from the JD by reading it twice:
#   - Required experience  -> weight 3 ("must-have")
#   - Important skills     -> weight 2 ("core")
#   - Preferred/nice items -> weight 1 ("nice-to-have")
#
# The example below targets a generic SaaS Account Executive role. Replace
# with the actual keywords from YOUR JD.
# =====================================================================

KEYWORD_GROUPS = [
    # --- Must-have (weight 3) ---
    ("Account Executive role",      3, ["account executive"]),
    ("B2B SaaS experience",         3, ["b2b saas", "saas"]),
    ("Full-cycle closing",          3, ["full cycle", "full-cycle", "closing", "close"]),
    ("Target segment",              3, ["smb", "commercial", "mid-market", "enterprise"]),
    ("Required CRM",                3, ["hubspot"]),
    ("Years of experience",         3, ["track record", "years", "year track"]),

    # --- Core (weight 2) ---
    ("Pipeline / forecasting",      2, ["pipeline", "forecast"]),
    ("Prospecting / outbound",      2, ["prospect", "outbound", "cold call"]),
    ("Discovery & demos",           2, ["discovery", "demo"]),
    ("Multi-stakeholder cycles",    2, ["multi-stakeholder", "multi-contact", "stakeholder"]),
    ("Prospecting tools",           2, ["zoominfo", "apollo", "sales navigator"]),
    ("Target market / geography",   2, ["united states", "u.s.", "canada", "remote"]),
    ("Negotiation",                 2, ["negotiation", "negotiate", "commercial"]),

    # --- Nice-to-have (weight 1) ---
    ("Domain / vertical",           1, ["insurance", "compliance", "fintech", "healthtech"]),
    ("AI / AI-native product",      1, ["ai-powered", "ai-native", "artificial intelligence"]),
    ("Self-sourcing pipeline",      1, ["self-source", "self-sourced"]),
    ("Quota overachievement",       1, ["overachiev", "exceeded", "exceeding"]),
    ("ARR / revenue results",       1, ["arr", "revenue", "$"]),
    ("Startup / fast-paced env",    1, ["startup", "early-stage", "zero-to-one"]),
]

# =====================================================================
# Below this line you should not need to edit anything.
# =====================================================================


def tex_to_text(path):
    """Strip LaTeX commands so we can keyword-match against the plain text."""
    raw = open(path, encoding="utf-8").read()
    m = re.search(r"\\begin\{document\}(.*)\\end\{document\}", raw, re.S)
    body = m.group(1) if m else raw
    body = re.sub(r"(?<!\\)%.*", "", body)        # strip comments
    body = body.replace(r"\\", " ")               # \\ line breaks
    body = re.sub(r"\\[A-Za-z]+\*?", " ", body)   # \command tokens
    body = re.sub(r"\\[^A-Za-z]", " ", body)      # escaped chars like \&
    for ch in "{}$~^[]":
        body = body.replace(ch, " ")
    return re.sub(r"\s+", " ", body).strip()


def score_keywords(text):
    low = text.lower()
    total_w = sum(w for _, w, _ in KEYWORD_GROUPS)
    got_w = 0
    hits, misses = [], []
    for label, w, syns in KEYWORD_GROUPS:
        found = next((s for s in syns if s in low), None)
        if found:
            got_w += w
            hits.append((label, w, found))
        else:
            misses.append((label, w))
    return got_w, total_w, hits, misses


def score_format(path, text):
    raw = open(path, encoding="utf-8").read()
    checks = [
        ("Selectable text, no images (no \\includegraphics)",
         "\\includegraphics" not in raw),
        ("Standard section headings present",
         all(h in text for h in ["Summary", "Experience", "Education"])),
        ("ATS-safe font (no fontspec or tikz)",
         not re.search(r"\\usepackage(\[[^\]]*\])?\{(fontspec|tikz)\}", raw)),
        ("No page header/footer (\\pagestyle{empty})",
         "\\pagestyle{empty}" in raw),
        ("Dated roles present",
         bool(re.search(r"(19|20)\d\d", text))),
        ("Bulleted achievements (\\begin{itemize})",
         "\\begin{itemize}" in raw),
        ("No <<PLACEHOLDER>> markers left",
         "<<" not in raw and ">>" not in raw),
        ("Single-column body (no multicols)",
         "\\begin{multicols}" not in raw),
    ]
    passed = sum(1 for _, ok in checks if ok)
    return passed, len(checks), checks


def report(path):
    text = tex_to_text(path)
    kw_got, kw_tot, hits, misses = score_keywords(text)
    fmt_got, fmt_tot, checks = score_format(path, text)

    kw_pct = kw_got / kw_tot * 100
    fmt_pct = fmt_got / fmt_tot * 100
    overall = round(kw_pct * 0.80 + fmt_pct * 0.20)

    print("=" * 72)
    print(f"ATS REPORT  ::  {path.split('/')[-1]}")
    print("=" * 72)

    print(f"\n1) KEYWORD MATCH ........ {kw_got}/{kw_tot} weighted  ->  {kw_pct:.0f}%")
    print("   Matched:")
    for label, w, found in hits:
        print(f"     [+{w}] {label:<32} (\"{found}\")")
    if misses:
        print("   Missing:")
        for label, w in misses:
            print(f"     [-{w}] {label}")

    print(f"\n2) PARSEABILITY / FORMAT . {fmt_got}/{fmt_tot} checks  ->  {fmt_pct:.0f}%")
    for label, ok in checks:
        print(f"     [{'PASS' if ok else 'FAIL'}] {label}")

    print("\n" + "-" * 72)
    print(f"   OVERALL ATS SCORE  =  {overall}/100   "
          f"(80% keywords + 20% format)")
    print("-" * 72 + "\n")
    print("Aim for 90%+ overall. Anything in the Missing list should be added")
    print("into your resume ONLY where it is honestly true.\n")
    return overall


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:  python3 04_ats_check.py path/to/your_resume.tex")
        sys.exit(1)
    for f in sys.argv[1:]:
        report(f)
