# Rulebook template

Copy this, fill every <…>, and save it as the person's own skill (for example `<company>-<topic>-log`) with `propose_skills`. Their scheduled tasks carry the same text inside their prompts, so the runs work even if the skill is never saved.

```markdown
---
name: <company>-<topic>-log
description: Log <company> <topic> notes (<TAG> <TYPE1> / <TAG> <TYPE2> / … emails or chat notes) into the <sheet name> sheet and write the <TAG> brief in <languages>.
---

# <COMPANY> — <TAG> log rulebook

## Who and what
- Owner: <full name>, <role>, <company>, <city>. Email: <address>. Time zone: <IANA zone>.
- What the work is: <one or two sentences, in their words>.
- Sheet: "<sheet title>", spreadsheet ID `<id>` (<where it lives>).
- Language: <e.g. plain, short, simple English, no abbreviations>. Briefs: <language 1>, then <language 2>.

## Access (decided by <name>; they can change it any time, and the newest decision wins)
- Connected apps / accounts: <e.g. Gmail (owner address), Google Sheets>
- May write in: <tabs and columns>. Everything else is read-only.
- May do without asking: <e.g. add new rows, update status / follow-up / next action, add dated notes, label emails, email the brief to the owner>
- Must ask first: <e.g. overwrite a filled cell, set Declined, add columns, fix data>. Deleting anything: always ask.
- May read: <e.g. own self-sent tagged emails; colleagues @domain only if unread and about the sheet>
- May email: <e.g. only the owner's address>
- Scheduled runs: <automatic approval | ask before connector actions>
When they change any of these in chat, update this section, every scheduled task prompt that carries it, and tell them what changed.

## When they message you directly (Claude or Claude Duet)
File notes into the sheet with the same rules, then say in 2–3 short lines what changed. Extra notes go into the Notes column as a new dated line.

## The sheet (<header rows>; data starts at row <n>)
Never touch the banner/counter rows, formulas, formatting, colours or dropdown rules.

**<Tab 1>** (one row per <thing>), columns A–<X>:
A <col> · B <col> · …
- <Column> choices: <exact dropdown list>
- House style: <e.g. unknown = "Unknown"; phones joined by " / "; emails by "; ">

**<Tab 2>** …
- Formulas to write in every new row n: <col> = `<formula with n>`

Linked dropdowns: <e.g. Tab 2 column A must match Tab 1 column A exactly>.

## Input: which emails to read
- Subject starts with "<TAG> <TYPE1>", "<TAG> <TYPE2>" … Gmail search: `subject:<TAG> -subject:"<TAG> DAILY" -label:<TAG>-Logged`.
- Skip "<TAG> DAILY" (Claude's own brief) and anything already labelled <TAG>-Logged.
- Read an attached .md first (from the entry page), otherwise the body. Record name from the attachment's "Subject:" line or the email subject after the dash.
- "Field: value" lines. A missing field = no change, never erase.
- Short forms accepted: <e.g. Y/N/Out/? and P/F/NA>.

Field → column (from the sheet map; header row <r>, first data row <d>, key column <K>):
- <TYPE1> → <Tab 1>: <Field>→B, <Field>→C, …
- <TYPE2> → <Tab 2>: …
- Friendly-word aliases (email word → sheet header): <e.g. Quantity → Qty; Price for one unit → Unit price>
- Read-only tabs/columns (reports, form responses, formulas, protected): <list>

Colleague emails: from @<domain>, still UNREAD, about something in the sheet → mention in the brief only. Never write, label or mark read.

## Writing rules
1. Find the record in <Tab 1> column A (ignore case and spaces). Clear small spelling difference → existing name, mention it.
2. New name → <add a new row automatically | ask first>.
3. Existing record: fill only empty cells. <Fields that may be updated>. Notes: never remove text; add "[d Mon] new text". A filled cell with a different value → do NOT overwrite; list under "Needs your OK". <Status values that need approval, e.g. Declined> → "Needs your OK".
4. Dates are real date values. <Default rule, e.g. no follow-up date → tomorrow 10:00 AM>. Missing event date → the email's date.
5. <Tabs that always get a new row per email>.
6. Write with USER_ENTERED.
7. NEVER delete anything (rows, cells, tabs, emails, labels). Never change formulas, formatting or dropdowns. Never mark emails read.
8. After writing, add the Gmail label "<TAG>-Logged".
9. Test emails (draft / test / dont respond) → don't write; label; mention "test skipped".
10. Unclear email → don't write, don't label; list it in the brief.

## The brief (<languages>, 3–4 short bullets each)
- Due today or overdue (<which date columns>) → list record + what to do.
- Nothing due → what changed in the last <N> days (`label:<TAG>-Logged newer_than:<N>d` + the sheet).
- Always add when present: what was just logged, "Needs your OK", unclear emails, unread colleague emails.

## Schedule (<days>, <time zone>)
These already run as scheduled tasks; do not create duplicates.
- <time>: <what> → <channel>
- <time>: <what, conditions> → <channel>

## Entry page
<link>
```
