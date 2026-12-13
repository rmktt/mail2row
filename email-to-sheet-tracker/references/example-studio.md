# Worked example: EXAMPLE STUDIO fabrication-supplier tracker (13 Dec 2026)

> Based on a real setup. The company, the people, the suppliers, their contact details, the file ID and the page link are replaced with made-up names or placeholders (`<OWNER>`, `owner@example.com`, `<SHEET_ID>`, `<ENTRY_PAGE_LINK>`). The structure, the decisions and the lessons are real.

Session date: Sunday 13 December 2026, about 4:38 PM – 6:52 PM (Riyadh time, UTC+3)
Built by: the studio's operations manager (`<OWNER>`) together with Claude, with a friend operating the computer during the session.

---

## 1. The person and the business
- **Who:** `<OWNER>`, Operations Manager at **EXAMPLE STUDIO**, Saudi Arabia. Work email: owner@example.com. Company domain: example.com.
- **What the company makes:** steel chairs and tables.
- **What the job involves here:** they and their team visit industrial workshops and factories that could **custom-fabricate** EXAMPLE STUDIO's designs (they pay the factory to build the tables and chairs). The visits work like interviews: is the workshop capable, and is it worth a contract? The goal is to narrow the list down to the best partners.
- **Language preference:** simple, clear English with no abbreviations ("my English isn't perfect"). Briefs should be in English **and** Arabic.

## 2. The problem to solve
- They track everything in a Google Sheet, but filling it in by hand after every visit is slow.
- **The idea:** after each visit, send an email to yourself with the information. Claude reads those emails through the Gmail connector on a schedule and fills in the sheet. Over time they'd "train" Claude on the pattern.
- **The goal:** make this "pro level", so it's easy to send, easy to track, and needs no manual sheet work.

## 3. What happened, step by step

### Step 1: First plan (4:38 PM)
Claude proposed this system:
1. Email yourself after each interview using a fixed subject tag.
2. Claude reads new tagged emails every day at chosen times, writes them into the sheet, and labels each email so nothing is entered twice.
3. Claude sends a short daily digest: what was added, what's missing, who needs a follow-up.
4. The "training" is saved as a written rulebook (a Claude skill), so every run follows the same rules and corrections stick.

Gmail and Google Sheets weren't connected yet, so Claude suggested connecting both.

### Step 2: Understanding the work better (4:45 PM)
They clarified: the workshops build **custom** pieces to EXAMPLE STUDIO's own designs, not ready-made products. That shifted the criteria toward working from drawings, sample/prototype quality, welding and fabrication quality, in-house finishing (powder coating), equipment (CNC, laser, bending), repeatability/quality control, and flexibility, on top of capacity, lead time, price and payment terms. Claude suggested a sample-tracking area, and it turned out the sheet already had one.

### Step 3: Finding the sheet (4:48 – 4:57 PM)
- They connected Gmail and Google Sheets.
- The sheet lives in a Google **shared drive**: EXAMPLE STUDIO → Suppliers → Fabrication → file **"EXAMPLE STUDIO — Fabrication Suppliers"**.
- The Sheets connector can only open a sheet from its direct link, not by searching for its name. They shared the **folder** link first.
- Claude opened the folder in its built-in browser. It wasn't signed in at first. Claude also searched Gmail for a link and found only two notices from 12 Dec saying they'd been added to the EXAMPLE STUDIO shared drive. There were no past supplier emails, so the inbox was a clean start.
- They signed in to Google in the built-in browser. Claude then read the file's ID from the Drive page: **`<SHEET_ID>`**.

Their instructions for the analysis:
- Analyse what is there and understand the workflow.
- Find the **minimal** email format Claude can follow to fill the sheet.
- Suggest improvements to make tracking easier, if needed.
- Learn the pattern they follow.
- **Do not delete anything without their confirmation. These are sensitive files.**

### Step 4: What Claude found in the sheet (about 5:00 PM)
The sheet has three tabs, all in the same style: dark charcoal header, gridlines hidden, rows 1–4 a banner with counters, row 5 the column headers, data starting at row 6. It's designed for 300 rows per tab.

**Tab 1, Suppliers ("[ 01 ] FABRICATION SUPPLIERS"):** "One row per workshop. Use the same supplier name in Quotes and Samples."
- Columns: Supplier, Status, Mobile / WhatsApp, City, Next follow-up, Next action, Laser cutting, Bending, Countersinking, Finishing, Assembly, Materials & thickness, Email, Map / location, Website, Notes.
- Status dropdown: Prospect, Contacted, Quote requested, Sampling, Approved, On hold, Declined.
- Capability dropdowns (laser through assembly): Yes, No, Outsourced, Unknown.
- Counters: total suppliers, number Approved, follow-ups due.
- Colours: follow-up dates that are due turn orange; Approved/Accepted turns green; Rework/Declined/Rejected turns red; alternate rows are shaded.

**Tab 2, Quotes ("[ 02 ] FABRICATION QUOTES"):** "Compare the same revision, quantity and scope. Enter amounts in SAR before VAT."
- Columns: Supplier, Status, Object / revision, Qty, Unit price, Setup / batch, Delivery / batch, Cost per unit, Batch total, Lead days, Quote date, Valid until, Material included, Scope / exclusions, Quote link.
- Status dropdown: Requested, Received, Shortlisted, Accepted, Declined. Material included: Yes, No, Partial.
- Formulas: Batch total = Qty × Unit price + Setup + Delivery. Cost per unit = Batch total ÷ Qty.
- Supplier must be picked from the Suppliers list.
- Counters: quotes, shortlisted, accepted. An expired "Valid until" date turns red. The tab was empty.

**Tab 3, Samples ("[ 03 ] SAMPLE INSPECTIONS"):** "Record each trial separately. Add a photo and the correction needed for any failed check."
- Columns: Supplier, Decision, Object / revision, Inspection date, Hole alignment, Bend accuracy, Screw fit, Edge quality, Finish, Stability, Corrective action, Recheck date, Photo link, Inspector.
- Decision dropdown: Pending, Approved, Rework, Rejected. Each check: Pass, Fail, N/A.
- Counters: samples, approved, rework.

**Data that was in the sheet (6 workshops, all in the same city; names are made up):**
1. **Demo Steel Workshop**: status Quote requested. Four phone numbers. Next follow-up written as the word "Tomorrow". Next action: "Designs sent – price not sent yet". All five capabilities Yes. Materials: mild steel, stainless, galvanized, aluminium; fiber laser up to 40–60 mm (mild steel). Website filled in. Notes: they toured the whole factory (lathe, laser, forming, welding, sanding and more); they also supply stainless and aluminium. "So far, this is the best factory I've visited"; professional work; large, well-known clients. **The clear front-runner.** It also had one sample row: Decision Pending, all checks Pass except Screw fit N/A, with no revision, date or inspector filled in.
2. **Sample Fabrication Co. (ورشة العينة)**: On hold. Stainless, aluminium, steel, copper (cladding), corten; thickness not stated. Countersinking Unknown.
3. **Test Metal Factory (مصنع التجربة)**: On hold. Stainless steel only, no aluminium. Countersinking and Assembly Unknown.
4. **Placeholder Products Company (PPC)**: On hold. Stainless, aluminium, galvanized, cold rolled. Several capabilities Unknown. Location: a street address with nearby landmarks.
5. **Mock Building Group (مجموعة البناء التجريبية)**: On hold. Steel, aluminium, glass. All capabilities Unknown. Email written "UNKOWN".
6. **Model Metal Furniture – النموذج للأثاث المعدني**: On hold. Aluminium, steel. All capabilities Unknown.

**The pattern they follow:** unknown values are written as "Unknown", not left blank; several phone numbers are joined with " / " and several emails with "; ".

**Problems Claude spotted (changed nothing at this point):**
- Demo Steel Workshop's follow-up date was the word "Tomorrow", so the "follow-ups due" counter showed 0 and the orange reminder didn't work. **Their decision:** ignore it. From now on they'll give exact dates. If they don't, Claude uses **tomorrow at 10:00 AM**.
- Demo Steel Workshop had a sample row while its status was still "Quote requested".
- The Quotes formulas only existed in row 6, so new rows need them added.
- A "UNKOWN" typo, and an approved counter with no label.

### Step 5: Decisions about the system (5:08 – 5:40 PM)
- **Claude Duet:** they want Claude Duet (Anthropic's proactive agent app, which uses the same skills and connectors as regular Claude) to be part of this. They can also message Duet extra notes. **The main input stays email to themselves.**
- **Missing date:** tomorrow at 10:00 AM.
- **Brief times (Saturday to Thursday, Riyadh time; Friday off):** 9:00 AM via Claude Duet, 4:00 PM by email. Later they added a **12:00 PM Duet message, only if work was done before 11:30**.
- **Brief content:** if something is due that day, say what. If not, summarize the last 2 days. Very short, in English and Arabic.
- **Access:** Claude and Duet both work with their company email.
- **Colleague emails:** count only if (1) they haven't opened the email yet, and (2) it's about something in the sheet. These are mentioned in the brief only, never written to the sheet.
- **New suppliers:** at first "wait", later **"when we have a new supplier, you log into the sheet also"**, so new rows are added automatically.

### Step 6: Visuals and examples
- Claude drew a flow diagram: inputs (your emails, colleague emails, notes to Duet) → Claude reads at scheduled times → rulebook check → Suppliers/Quotes/Samples tabs → email labelled FAB-Logged → briefs (9 AM Duet, 4 PM email).
- They asked what goes into the Suppliers tab, then asked for worked examples:
  - **New company example:** "Example Metal Works", status Contacted, Dammam, mild steel + galvanized up to 3 mm, powder coating outsourced, follow-up 17 Dec "send chair drawings rev B". Becomes a new row.
  - **Existing company example:** a QUOTE for Demo Steel Workshop: Chair C-01 rev B, quantity 50, 420 SAR per unit, setup 1,500, delivery 300, lead time 21 days, valid until 31 Dec, material included, packaging excluded → new Quotes row; batch total **22,800 SAR**, cost per unit **456 SAR**; the supplier's next action and follow-up updated; a dated line added to Notes; nothing else overwritten.
  - **Example 4:00 PM email** with English and Arabic sections.
- **What "FAB" means:** short for **fabrication** (making things from metal: cutting, bending, welding, coating). The sheet already uses "OPERATIONS / FAB". The four subject tags are **FAB VISIT**, **FAB QUOTE**, **FAB SAMPLE** (the owner writes these) and **FAB DAILY** (Claude's 4 PM email, which Claude skips when processing).

### Step 7: Overview picture (PNG)
- Claude made a one-page PNG infographic: "EXAMPLE STUDIO — Supplier tracking" (Arabic subtitle: متابعة الموردين – كيف يعمل النظام), with four steps: You send → Claude checks the rulebook → Your Google Sheet is updated → You get a brief, plus a "Still open" section.
- They couldn't see it at first; Claude re-sent it as a download.
- Their feedback: the VISIT template was missing **Email** and **Website**, and there should be **no shortcuts**. Every field needed its full name in easy English. Claude rebuilt the image with complete templates in the same order as the sheet columns.

### Step 8: Changes made to the Google Sheet (their approval: "I do want the sheet details")
Only these changes, nothing deleted:
1. Suppliers tab: added column **Q "Last contact"** (date format) and column **R "Rating (1–5)"** (dropdown 1–5), styled like the other headers.
2. Fixed Mock Building Group's email from "UNKOWN" to "Unknown".

### Step 9: The final email format (full words, simple English)
Subject is "FAB VISIT – Supplier name", "FAB QUOTE – Supplier name" or "FAB SAMPLE – Supplier name". Write only what you know; empty lines never erase anything.

**FAB VISIT** (→ Suppliers tab)
```
Status: (Prospect / Contacted / Quote requested / Sampling / Approved / On hold / Declined)
Mobile / WhatsApp:
City:
Next follow-up date:
Next action:
Laser cutting: (Yes / No / Outsourced / Unknown)
Bending:
Countersinking:
Finishing:
Assembly:
Materials and thickness:
Email:
Map / location link:
Website:
Notes:
Last contact date:
Rating (1 to 5):
```

**FAB QUOTE** (→ Quotes tab, SAR before VAT)
```
Quote status: (Requested / Received / Shortlisted / Accepted / Declined)
Item and revision:
Quantity:
Price for one unit (SAR, before VAT):
Setup cost for the batch (SAR):
Delivery cost for the batch (SAR):
Lead time (days):
Quote date:
Valid until:
Material included: (Yes / No / Partial)
What is not included:
Quote link:
```

**FAB SAMPLE** (→ Samples tab)
```
Decision: (Pending / Approved / Rework / Rejected)
Item and revision:
Inspection date:
Hole alignment: (Pass / Fail / N/A)
Bend accuracy:
Screw fit:
Edge quality:
Finish:
Stability:
What needs to be fixed:
Recheck date:
Photo link:
Inspector:
```

### Step 10: The "FAB entry" web page (6:18 PM)
Their idea: a permanent HTML page to make writing these entries easier:
- Three choices at the top: **Visit, Quote, Sample**. Picking one shows only its fields.
- Any field with a fixed list (status, Yes/No/Outsourced/Unknown, Pass/Fail/N/A, rating 1–5) becomes **tap-to-choose buttons**.
- At the bottom right: **"Save as .md"**, which turns the filled form into a Markdown file to send as the email.

What Claude built and published (private to their account): **`<ENTRY_PAGE_LINK>`**
- Dark charcoal style matching the sheet, with an Arabic subtitle (نموذج تعبئة بيانات الموردين). Works on phone and computer.
- Supplier name box with their 6 suppliers as suggestions. Typing a new name shows "New supplier — a new row will be added to the sheet."
- Date pickers; "today" is filled automatically for Last contact, Quote date and Inspection date. The follow-up field reminds them that empty = tomorrow 10:00 AM.
- A live preview of the email on the right, with only filled fields included.
- On Quotes it shows the batch total and cost per unit as they type.
- Buttons: **Save as .md** (file named like `FAB QUOTE - Demo Steel Workshop - 2026-12-13.md`), **Copy text** (backup), **Clear** (tap twice, so it can't happen by accident). Drafts are kept on the device.
- How to open it on a phone: the Claude app (same account) → this chat → tap the card, or open the link in a phone browser; add it to the home screen.

### Step 11: The real test (6:40 PM)
- They filled in the page and emailed the .md file to themselves: subject "FAB VISIT draft", attachment `FAB VISIT - Test Supplier - 2026-12-13.md`, with test data (supplier "Test Supplier", Prospect, all capabilities Yes, rating 5, notes "This is a draft dont respond").
- Claude found the email, opened the attachment and read all 15 fields correctly. It showed the row it **would** have added, but **did not write it**, because it was a test.
- What they learned: the subject only needs to start with "FAB". Claude reads the attached file first, and pasting the text into the body works too.
- Their reaction: "I feel smart, I've done something that cuts out the work."

### Step 12: Going live (6:42 PM): "save everything, initialize the work, we are ready"
1. Created the Gmail label **FAB-Logged** (dark green) and put it on the test email so it's never logged.
2. Created **three scheduled tasks** that run **in the cloud**. Their PC and the Claude app don't need to be open, which was important to them; they use Duet so nothing has to run 24/7.
   - **9:00 AM, Saturday–Thursday:** reads new FAB emails, updates the sheet, sends the morning brief as a phone notification.
   - **12:00 PM, Saturday–Thursday:** logs FAB emails received before 11:30 and sends a short update **only if** something was logged between 9:00 and 11:30. Otherwise it stays silent.
   - **4:00 PM, Saturday–Thursday:** reads new FAB emails, updates the sheet, emails **"FAB DAILY – <Day> <date>"** to owner@example.com with English and Arabic sections and the sheet link.
   - Friday: no runs. Friday emails get picked up Saturday at 9:00.
   - First run: Monday 14 Dec 2026 at 9:00 AM.
3. Saved the full **rulebook as a Claude skill** called "example-fab-log" (see `example-rulebook-fab-log.md`), so Claude and Claude Duet follow the same rules.
4. **Memory:** it was off. They turned on "Search and reference chats", "Generate memory from chats" and "Include sensitive topics in memory". Claude gave them a short memory note to paste into Claude's memory.
5. Shared how to share the chat: the Share button in the top right, invite by email (view-only), or "Anyone at [organization]".

## 4. The rulebook (how Claude fills the sheet)
- Reads emails whose subject starts with FAB VISIT / FAB QUOTE / FAB SAMPLE, skips FAB DAILY and anything already labelled FAB-Logged. Reads an attached .md first, otherwise the email body. Format is "Field: value" lines.
- Short forms are accepted (Y/N/Out/? and P/F/NA).
- **Finding the supplier:** match the Suppliers column A name (ignoring case and spaces). A clear small spelling difference uses the existing name and gets flagged. A new name gets a new row.
- **Existing supplier:** fill only empty cells. Status, Next follow-up, Next action, Last contact and Rating can be updated. Notes are **never removed**; a new dated line like "[13 Dec] …" is added.
- **A filled cell with a different value is never overwritten**; it's listed under "Needs your OK".
- **Never set a supplier to Declined** without the owner's OK.
- **Dates:** a follow-up with a date only → that date at 10:00 AM. No follow-up date → tomorrow at 10:00 AM. Missing visit/quote/inspection dates → the email's date.
- **Quotes and Samples:** always a new row. The quote formulas are added to every new row.
- **NEVER delete anything:** no rows, cells, tabs, emails or labels. Never change formulas, formatting or dropdowns. Never mark emails as read.
- After logging an email → add the label FAB-Logged. Test emails → skip and label. Unclear emails → don't touch; flag in the brief.
- **Brief:** English then Arabic, 3–4 short bullets each. Covers what's due today or overdue; otherwise what changed in the last 2 days; plus anything just logged, items that need the owner's OK, unclear emails, and unread colleague emails about suppliers.

## 5. Still open
- Is Demo Steel Workshop's sample row a real trial piece, and should its status change to "Sampling"? (Left unchanged for now.)
- Who the sample inspectors are. (For now, whoever is named in each Sample email.)

## 6. Tools used in the session
Claude (Opus 5.5) in the Claude desktop app, with the Gmail connector, Google Sheets connector, Claude's built-in browser (to read the file ID from Google Drive), a published Claude page (artifact) for the FAB entry form with a file-download feature, scheduled tasks (cloud), a Claude skill (rulebook), Claude memory, and Claude Duet.

## 7. Before → after
- **Before:** visit a workshop, remember details, later open the sheet and fill 15+ columns by hand. Follow-ups tracked as words like "Tomorrow", so reminders didn't work. No daily overview.
- **After:** after a visit, tap through a form on the phone (about 1 minute) → save → email it to yourself. Claude files it into the right tab three times a day, never deletes or overwrites, flags conflicts, and sends a bilingual brief (morning and midday on the phone, afternoon by email). Nothing has to stay open on the computer.
- **Built in about 2 hours**, by an operations manager (not a developer) and a friend at the computer, talking to Claude in plain language.
- **Privacy:** every name, phone number, email address, file ID and link in this file is made up or a placeholder. When you write up your own setup, keep real supplier contacts out of anything public.
