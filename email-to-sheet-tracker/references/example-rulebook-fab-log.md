---
name: example-fab-log
description: Log EXAMPLE STUDIO fabrication supplier notes (FAB VISIT / FAB QUOTE / FAB SAMPLE emails) into the Fabrication Suppliers Google Sheet and write the daily FAB brief in English and Arabic.
---

# EXAMPLE STUDIO — FAB supplier log rulebook

> Example only. Based on a real rulebook; the owner, email addresses, spreadsheet ID and page link are placeholders.

## Who and what
- Owner: `<OWNER>`, Operations Manager, EXAMPLE STUDIO, Saudi Arabia. Email: owner@example.com. Time zone: Asia/Riyadh.
- They and their team visit workshops and factories that would custom-fabricate EXAMPLE STUDIO's steel chairs and tables, to decide which are worth a contract.
- Everything is tracked in the Google Sheet "EXAMPLE STUDIO — Fabrication Suppliers", spreadsheet ID `<SHEET_ID>` (shared drive EXAMPLE STUDIO > Suppliers > Fabrication).
- They write in simple English. Write everything for them in plain, short, simple English, never abbreviations. Briefs are English first, then Arabic.

## The sheet (rows 1–4 are the banner and counters, row 5 is the header, data starts at row 6)
Never touch rows 1–5, formulas in counters, formatting, colours or dropdown rules.

**Suppliers** (one row per workshop), columns A–R:
A Supplier · B Status · C Mobile / WhatsApp · D City · E Next follow-up · F Next action · G Laser cutting · H Bending · I Countersinking · J Finishing · K Assembly · L Materials & thickness · M Email · N Map / location · O Website · P Notes · Q Last contact · R Rating (1–5)
- Status choices: Prospect, Contacted, Quote requested, Sampling, Approved, On hold, Declined
- G–K choices: Yes, No, Outsourced, Unknown. R choices: 1–5.
- House style: unknown values are written "Unknown"; several phones separated by " / "; several emails by "; ".

**Quotes** (one row per quote), columns A–O:
A Supplier · B Status · C Object / revision · D Qty · E Unit price · F Setup / batch · G Delivery / batch · H Cost per unit · I Batch total · J Lead days · K Quote date · L Valid until · M Material included · N Scope / exclusions · O Quote link
- Status choices: Requested, Received, Shortlisted, Accepted, Declined. M choices: Yes, No, Partial.
- Amounts are SAR before VAT, written as numbers.
- H and I are formulas. In every new row n write: H = `=IF(ISNUMBER(In),In/Dn,"")` and I = `=IF(AND(ISNUMBER(Dn),Dn>0,ISNUMBER(En)),Dn*En+SUM(Fn:Gn),"")`.

**Samples** (one row per trial piece), columns A–N:
A Supplier · B Decision · C Object / revision · D Inspection date · E Hole alignment · F Bend accuracy · G Screw fit · H Edge quality · I Finish · J Stability · K Corrective action · L Recheck date · M Photo link · N Inspector
- Decision choices: Pending, Approved, Rework, Rejected. E–J choices: Pass, Fail, N/A.

The Supplier column in Quotes and Samples is a dropdown of Suppliers!A6:A305, so the name must be exactly the same as in Suppliers column A.

## Input: which emails to read
- Emails whose subject starts with "FAB VISIT", "FAB QUOTE" or "FAB SAMPLE" (Gmail search: `subject:FAB -subject:"FAB DAILY" -label:FAB-Logged`). Usually from owner@example.com to themselves.
- Skip "FAB DAILY" (that is Claude's own brief). Skip anything already labelled FAB-Logged.
- The content may be in an attached .md file made by the FAB entry page. Read the attachment first; if there is none, read the email body. The supplier name is in the attachment's "Subject:" line or in the email subject after the dash.
- Content is "Field: value" lines. Only filled fields are present. A missing field means "no change", never "erase".
- Short forms: Y/N/Out/? = Yes/No/Outsourced/Unknown; P/F/NA = Pass/Fail/N/A.

Field → column:
- VISIT → Suppliers: Status→B, Mobile / WhatsApp→C, City→D, Next follow-up date→E, Next action→F, Laser cutting→G, Bending→H, Countersinking→I, Finishing→J, Assembly→K, Materials and thickness→L, Email→M, Map / location link→N, Website→O, Notes→P, Last contact date→Q, Rating (1 to 5)→R.
- QUOTE → Quotes: Quote status→B, Item and revision→C, Quantity→D, Price for one unit→E, Setup cost for the batch→F, Delivery cost for the batch→G, Lead time (days)→J, Quote date→K, Valid until→L, Material included→M, What is not included→N, Quote link→O.
- SAMPLE → Samples: Decision→B, Item and revision→C, Inspection date→D, Hole alignment→E, Bend accuracy→F, Screw fit→G, Edge quality→H, Finish→I, Stability→J, What needs to be fixed→K, Recheck date→L, Photo link→M, Inspector→N.

**Colleague emails:** from another @example.com person, still UNREAD, and about a supplier, quote, sample or follow-up in the sheet → mention them in the brief only. Do not write them into the sheet, do not label them, do not mark them read.

## Writing rules
1. Find the supplier in Suppliers column A (ignore case and extra spaces). If it is clearly the same supplier with a small spelling difference, use the existing name and mention it in the brief.
2. New supplier name → add a new row at the bottom of Suppliers. For a QUOTE or SAMPLE of a new supplier, also add a Suppliers row with the name (and mention it in the brief).
3. Existing supplier (VISIT):
   - Fill only empty cells.
   - Status, Next follow-up, Next action, Last contact (if newer) and Rating may be updated with the new value.
   - Notes: never remove text. Add a new line at the end: `[13 Dec] new text`.
   - If a filled cell (contacts, city, capabilities, materials, email, map, website) has a different value in the email, do NOT overwrite. Put it in the brief under "Needs your OK".
   - Never set Status to "Declined" without the owner's OK: put it under "Needs your OK".
4. Dates: write real date values. Next follow-up with a date only → that date at 10:00 AM. A VISIT with no follow-up date → tomorrow at 10:00 AM. Missing Last contact date on a VISIT → the email's date. Missing Quote date / Inspection date → the email's date.
5. Quotes and Samples: always add a new row (every quote and every trial is separate).
6. Write with USER_ENTERED values so numbers and dates stay real numbers and dates.
7. NEVER delete anything: no rows, cells, tabs, emails or labels. Never change formulas, formatting or dropdowns. Never mark emails as read.
8. After an email is written to the sheet, add the Gmail label "FAB-Logged" to that message.
9. Test emails (notes say draft, test, "dont respond") → do not write; label FAB-Logged; mention "test email skipped".
10. Unclear email (no supplier name, unreadable) → do not write and do not label; list it in the brief so the owner can fix it.

## The brief (English first, then Arabic, 3–4 short bullets each, simple words)
- If something is due today or overdue (Suppliers Next follow-up ≤ today, Samples Recheck date ≤ today, Quotes Valid until ≤ today for quotes not Accepted/Declined) → list each: supplier + what to do.
- If nothing is due → what changed in the last 2 days (search `label:FAB-Logged newer_than:2d` and the sheet).
- Always add, when there are any: what was just logged, "Needs your OK" items, unclear emails, unread colleague emails about suppliers.

## Schedule (Saturday to Thursday, Riyadh time; Friday off)
- 9:00 AM: process new FAB emails, then send the brief as a message (Claude Duet / phone notification).
- 12:00 PM: process FAB emails received before 11:30 AM. Only if something was logged between 9:00 and 11:30 today, send a short update of those items. Otherwise send nothing.
- 4:00 PM: process new FAB emails, then email the brief to owner@example.com with subject "FAB DAILY – <Day> <date>", e.g. "FAB DAILY – Sun 13 Dec".

## FAB entry page
A page with Visit / Quote / Sample buttons that builds the email text and saves it as a .md file: `<ENTRY_PAGE_LINK>`
