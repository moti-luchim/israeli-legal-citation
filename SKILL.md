---
name: israeli-legal-citation
description: Build and verify Israeli legal citations (כללי האזכור האחיד) inside a document. Use when drafting or proofreading a Hebrew legal text, when a citation has to be produced for a case, statute or regulation, or when existing citations in a document must be checked for structure, punctuation, party names and publication details.
---

# Israeli legal citation — build and verify

## When this applies

Any Hebrew legal document that cites Israeli case law or legislation: a brief, a memorandum, a seminar paper, a judgment draft. Also any time a citation has to be produced from raw details (procedure, number, year, parties, publication date).

## The two jobs

1. **Build a citation** from details you already hold. Use `format_citation.py` so the punctuation is never typed by hand:

   ```bash
   python3 format_citation.py case --kind civil --number 1234 --year 20 --a פלוני --b אלמוני --published 15.3.2021
   python3 format_citation.py statute --section 14 --law "חוק החוזים (חלק כללי)" --hebrew-year התשל״ג --year 1973
   ```

2. **Check citations that already exist** in the text:

   ```bash
   python3 format_citation.py check "<the citation exactly as it appears in the document>"
   ```

## Rules the tool enforces

- Hebrew geresh (׳) and gershayim (״) only. A straight quote inside a citation is a defect.
- Parties are separated by נ׳.
- The case year is two digits after the slash (`1234/20`).
- A publication note sits in round brackets right after the case name: `(פורסם בנבו, 15.3.2021)`.
- A statute reads `סעיף [number] ל[name], [Hebrew year]-[Gregorian year]`; a regulation reads `תקנה [number] לתקנות [name], ...`.
- Every citation closes with a full stop.

The structural rules, and a table for each procedure, are in `CITATION-RULES.md`.

## What the tool cannot do

It checks shape, not truth. Before a citation goes into a delivered document, confirm that the authority exists, that the parties and the number are exactly right, and that the ruling is still good law. Check against Nevo, the Judicial Authority site or the Knesset records.

- A citation you did not verify is marked `(דורש אימות במקור)` and is never presented as verified.
- Never invent a case number, a party name or a date to fill a gap. Report the gap instead.
- Do not describe versions inside the document: cite the correct source, and report any missing source separately.

## Workflow for a document

1. Extract every citation from the text, in the order it appears.
2. Run `check` on each one and fix the structural findings.
3. Verify each authority against an official source; mark what you could not verify.
4. Return the document with the corrections inside it (track changes where the format supports it), not as a separate report.

## Working inside the document

- Corrections go into the same file as tracked changes. Never return a second document, and never a separate report in place of the fixes.
- A comment on a specific passage is anchored to that passage as a comment; general remarks go at the end of the document.
- Before delivery, open the final file in the word processor and confirm the tracked changes and any required emphasis actually appear there.
- Cite the correct source and nothing about its versions: if the text follows an amendment, the citation names that amendment, and any missing source is reported separately rather than explained inside the paper.
- Check every citation against the two references the citation rules rest on: the Israeli Uniform Citation Rules and the Bluebook guide. A citation reviewed against only one of them is not reviewed.
