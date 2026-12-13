---
name: email-to-sheet-tracker
description: Adapt to a company's existing spreadsheet (tabs, headers, dropdowns, formulas, style), then set up emailed notes from a tap-to-fill entry page that Claude files into the right columns on a schedule, never deleting anything, with daily briefs. For supplier visits, sales calls, inspections, interviews or any tracker filled by hand.
---

# Email-to-sheet tracker

Turn a "fill the spreadsheet by hand after every visit/call/inspection" habit into a system:

**entry page → .md file → email to yourself → Claude reads it on a schedule → writes the right tab of the sheet → labels the email → sends a short brief.**

Built for non-technical people. Speak simply, show examples, change nothing in their files without a clear yes. `references/example-studio.md` tells a complete setup based on a real one (a steel-furniture studio in Saudi Arabia tracking fabrication suppliers; names and contact details are made up), and `references/example-rulebook-fab-log.md` is its finished rulebook. Skim both before you start.

**Every user gets their own version.** The entry page, rulebook and scheduled runs are always rebuilt for the specific person from their own operation context (Phase 0). Never hand someone the example as-is.

## Golden rules (repeat them to the person and keep them)
0. **The sheet leads.** Adapt to the sheet the company already has: its tabs, headers, dropdowns, formulas and style. Never ask them to restructure it just to fit the system.
1. **Never delete anything** (rows, cells, tabs, emails, labels) without explicit confirmation. Treat their sheet as sensitive.
2. **Fill, don't replace.** Empty cells get filled. A filled cell with a different new value goes to "Needs your OK". Notes only grow, with a new dated line.
3. **Missing field = no change**, never "erase".
4. **Read before you propose.** Learn the sheet's real columns, dropdowns, formulas and house style before designing anything.
5. **Ask only what changes the build.** Show a concrete example instead of an abstract question.
6. **Match their language level.** If they ask for simple English, use full words and no abbreviations everywhere: the email fields, the page, and the briefs.

## Phase 0: Request the operation context (required, before building anything)
The agent must collect the person's operation context first. Every part of their build comes from it: the entry page's `CONFIG`/`KINDS`, the rulebook and the scheduled prompts. Ask in plain words, a few questions at a time (use `AskUserQuestion` for choice questions and plain text for open ones). Skip anything they've already said, and anything you can read later from their sheet (Phase 3). After the sheet is read, ask only for what's still missing.

**A. The operation**
1. Company name and your role.
2. What you do out in the field: visits, calls, inspections, interviews, deliveries…
3. What decision the tracker helps you make (for example "which workshop gets the contract").
4. What one tracked thing is called: supplier, client, site, candidate, project… → `RECORD_LABEL`, `NEW_RECORD_MSG`

**B. The tracker**
5. Where it lives: a link to the Google Sheet (or Excel/OneDrive), or "I don't have one yet" (then design the tabs with them).
6. Who else writes in it or sends you updates (colleagues' email domain).

**C. The entry types (one per tab or event)**
7. Which moments produce information? (for example Visit, Quote, Sample) → one `KINDS` entry each: `title`, `sub` (when to use it → which tab)
8. For each type: the fields to write, in sheet order and in their words → `fields`
9. For each field with fixed choices: the exact list (copy it from the sheet's dropdown when there is one) → `t:"chips"`, `o:[…]`
10. Which fields are dates (and which should default to today), numbers, or long notes → `t:"date"` (`today:1`), `"num"`, `"area"`
11. Is there a price/quantity form that needs a live total? Which currency? → `calc`

**D. Words and look**
12. One short tag word for email subjects (suggest one taken from their sheet or field, for example "FAB") → `TAG_PREFIX`
13. Page title, and an optional second-language subtitle → `TITLE`, `SUBTITLE`, `SECOND_LANG`
14. Existing record names (read them from the sheet's first column when possible) → `RECORDS`
15. How simple the wording should be (for example "simple English, no abbreviations").

**E. Rules and rhythm**
16. Their email address, time zone and working days (weekends differ by country).
17. Brief times, where each brief goes (phone notification, email, Claude Duet), and the brief languages.
18. Default when a date is missing (for example tomorrow at 10:00 AM).
19. New name → add a row automatically, or ask first?
20. Which changes always need their OK (for example status "Declined", overwriting a filled cell).
21. Colleague emails: include them? Under what condition (for example "only if I haven't opened it and it's about the sheet")?

**F. Access: what the agent may do (the user decides, and can change it any time)**
22. Which apps to connect (mail, sheet, Drive, browser), and which mailbox or account.
23. Which sheet, and which tabs and columns the agent may write in. Everything else is read-only.
24. What the agent may do on its own: add new rows, update status, update follow-ups, add notes, label emails, send the brief email to them.
25. What always needs their OK first: for example overwriting a filled cell, setting Declined/Rejected, adding a column, fixing data. Deleting always needs a yes.
26. Whose emails the agent may read: only their own self-sent notes, or colleagues' too, and under what condition.
27. Who the agent may email: by default only the user's own address.
28. Whether scheduled runs may act without waiting (automatic approval), or must ask before each connector action.

Write these answers into an **Access** section of the context summary and the rulebook (see "Access settings" below).

Then reply with:
- a short plan: the chain above, what their brief will look like, and anything still missing;
- a **context summary** they can correct, laid out as a table: question → their answer → where it's used (page `CONFIG`/`KINDS`, rulebook, schedule). Keep this summary up to date. When they change something later ("add a field", "rename a status", "new supplier list"), update the summary first, then edit their entry page (republish their artifact), their rulebook skill and their scheduled prompts to match, and tell them which of the three changed.

Draw the chain as an inline diagram if visuals are available.

## Access settings: always the user's decision, always editable
The access answers from Phase 0 (group F) aren't fixed. The user can widen or narrow them at any time, and the agent must follow the newest decision.

**When the user changes an access decision in chat** (for example "don't add new suppliers on your own anymore", "you can also read Sara's emails", "stop emailing me, only notify my phone", "you may now fix typos without asking"):
1. Repeat the change back in one sentence and confirm it, if it widens access (more data, more actions, more recipients).
2. Update the **Access** row of the context summary.
3. Update the **Access** section of their rulebook skill (propose the edit with `propose_skills`) and the prompt of **every** scheduled task that carries the rulebook (`update_trigger`).
4. If the change needs a connection added or removed, show the connector card (`SuggestConnectors`), or tell them to disconnect it in their connector settings on claude.ai.
5. Tell them exactly what changed and where (rulebook / which scheduled tasks / connectors).

**What the user can also change themselves, without the agent:**
- **Connectors:** connect, disconnect, or set individual tools to need approval, in their claude.ai connector settings.
- **Scheduled tasks:** pause, delete, change the time, or switch "Automatically approve" on or off in each task's settings (where their organization allows it).
- **Their files:** who can open the sheet is controlled by Google (or Microsoft) sharing. The agent can only reach what the connected account can reach.
- **Memory:** on or off, and what it holds, in Settings → Your Claude → Memory.

Defaults when the user hasn't decided: read only their own tagged emails; write only the agreed tabs; add rows and fill empty cells; never overwrite, delete or decline without a yes; email only the user; the user chooses the scheduled-task approval setting.

## Phase 1: Connect the tools
- Search the connector registry for the mail app and the sheet app (`SearchMcpRegistry` with keywords like ["gmail", "google sheets"]; for Microsoft, ["outlook", "excel", "onedrive"]). Then show the cards with `SuggestConnectors`. The person clicks connect; you can't do it for them.
- Confirm they're connected afterwards with `ToolSearch` (for example "google sheets spreadsheet gmail") before going on.
- Useful extras: Google Drive (to search files by name), a browser (to read a file ID from Drive).
- No sheet connector for their app? Offer a Claude Sheets artifact or a Google Sheet copy instead, and say what changes.

## Phase 2: Find the exact sheet
The Google Sheets connector opens a file **by ID only**, not by name. Ways to get the ID, easiest first:
1. Ask for the file's own link: right-click the file → Share → Copy link. It starts with `docs.google.com/spreadsheets/d/<ID>/`.
2. Google Drive connector: `search_files` by name.
3. Gmail: search for the title or "docs.google.com/spreadsheets" in share notifications.
4. Browser: open the folder link they gave. If the browser isn't signed in, they sign in themselves (never type their password). Then read the ID from the page, for example `[...document.querySelectorAll('[data-id]')].map(e=>({id:e.dataset.id,t:e.innerText.slice(0,80)}))`.

A folder link (`drive.google.com/drive/folders/...`) is not the file link. Say so in plain words.

## Phase 3: Analyse the existing sheet (read only, and the heart of the skill)
The system has to fit the sheet the company **already** has, not the other way round. Read it fully before you design anything, and let the sheet decide the email types, fields, choices and write rules.

### 3a. Pull the structure in one call
`get_spreadsheet` with `includeGridData: true`, one range per tab (`"<Tab>!A1:AZ60"`; 60 rows is enough, and wider if the header runs past AZ), and these fields:
`properties.title, properties.timeZone, namedRanges, sheets.properties, sheets.merges, sheets.conditionalFormats, sheets.protectedRanges, sheets.charts.chartId, sheets.data.startRow, sheets.data.startColumn, sheets.data.rowData.values.userEnteredValue, sheets.data.rowData.values.effectiveValue, sheets.data.rowData.values.formattedValue, sheets.data.rowData.values.dataValidation, sheets.data.rowData.values.userEnteredFormat.numberFormat, sheets.data.rowData.values.hyperlink`
(`sheets.dataValidations` is not a valid field; validation lives on each cell.) For a very big file, do it a few tabs at a time. Save the JSON result to `sheet.json` (if the tool already saved its result to a file, use that path).

### 3b. Run the analyser
`python3 scripts/analyze_sheet.py sheet.json --tag <TAG> --out sheet-analysis`
It writes, as **drafts**:
- `sheet-map.md`: for every tab, the header row, first data row, banner/counter rows, frozen rows, **role** (entity = one row per thing, updated in place · log = one row per event, always append · report = dashboard/summary, never write · list = feeds dropdowns), **key column** (the name you match on), and for every column: its letter, type (choice with the exact list · lookup linked to another tab · checkbox · date · number · link · long text · formula), **write policy**, sample values, the **house style** (how unknowns are written, list separators), and **problems** (text in date columns, formulas in only one row).
- `email-templates.md`: one email type per input tab, fields in sheet order, dropdown choices in brackets.
- `kinds-draft.js`: a ready `KINDS` block for the entry page.
- the column → field mapping lines for the rulebook.

### 3c. Check the draft with your own eyes
The script guesses; you decide. Open the values (`get_values` on a tab, if needed) and correct anything wrong:
- **Header in two rows or merged** (a group title above the real headers) → use the lower row and keep the group names as section hints.
- **Several tables in one tab** (blocks separated by empty columns or rows) → treat each block as its own target with its own range.
- **Google Forms response tab** (first column "Timestamp", linked to a form) → never write there; the form owns it. Target another tab, or propose sending entries through the form instead.
- **Report / dashboard / pivot tabs, QUERY / IMPORTRANGE / ARRAYFORMULA columns** → read-only. An ARRAYFORMULA in the header row fills the column by itself: never write in it.
- **Lookup lists** (a tab that only feeds dropdowns) → add to it only with a yes. A new name usually means adding it there first.
- **Protected ranges and hidden columns** → leave them alone and mention them.
- **Checkbox columns** → write TRUE/FALSE, shown as Yes/No in the email.
- **Strict dropdowns** → the email must use the exact choice; map near-misses ("approved" → "Approved") and flag anything else.
- **Key column with duplicates** in an entity tab → ask what makes a row unique (for example name + city).
- **No dropdowns at all** → infer choices from the values in use (show them and ask), and suggest adding dropdowns (with a yes).
- **Excel / OneDrive or other apps**: the connector's output differs. Build the same picture by hand (headers, types, lists, formulas, roles) and write it in the same sheet-map format, or convert their data into that JSON shape and run the script.
- **No sheet yet**: design the tabs with them from their Phase 0 answers (one entity tab plus one log tab per event type is a good start), create it, then analyse it like any other.

### 3d. Report, then confirm
Send the person a short, plain summary: each tab and what it's for, the email types you propose, the fields per type, what you'll never touch, the problems you found, and questions about anything the sheet couldn't answer. **Change nothing yet.** Their corrections go into the context summary.

## Phase 4: Turn the sheet map into the email format and page
- **One email type per input tab** (entity or log), all sharing one short subject tag. Borrow a word the sheet already uses (for example "FAB" for fabrication): `<TAG> <TYPE> – <key value>`. Reserve `<TAG> DAILY` for Claude's own email so it never processes itself.
- **Fields = the sheet's own column headers, in sheet order**, minus the key (it's in the subject) and minus formula columns (the sheet calculates them). If the person wants simpler words than a header ("Qty" → "Quantity"), keep a field → column alias list in the rulebook. The email can use friendly words while still landing in the right column.
- Dropdown columns show their exact choices in brackets. Checkboxes show (Yes / No). Dates are full dates. Money says the currency and whether VAT is included (copy the sheet's own guidance line if it has one).
- Only filled fields are sent. Short forms (Y/N, P/F) are accepted but never required.
- Paste `kinds-draft.js` into the entry page's `KINDS` and adjust: friendly labels, `today:1` on "date of this event" fields, `calc` for quantity × price forms.
- Show three worked examples built from **their real rows**: a **new record**, an **update to an existing record** (with a before → after of the exact cells, following each column's write policy), and the **brief**. People decide much faster from examples.
- Put the full column map (tab, header row, first data row, key, every field → column letter, write policy, formulas to copy, read-only tabs) into the rulebook. The scheduled runs depend on it.

## Phase 5: Agree the rules (ask what's still open; one question each)
- Default date when none is given (for example tomorrow at 10:00 AM).
- New record name → add a row automatically, or ask first?
- Which fields may be updated (status, next follow-up, next action, rating) and which need approval (for example Declined/Rejected).
- Colleague emails: include? (A good default: only if unread **and** about the sheet; mention in the brief only, never write.)
- Schedule: days, times and time zone, and where each brief goes (phone notification, email, Claude Duet). Conditional runs, for example "midday only if something was logged before 11:30".
- Brief: languages, length, content (due today → list; nothing due → last N days).

## Phase 6: Sheet improvements (only with a yes)
Typical useful additions: a "Last contact" date column and a "Rating (1–5)" dropdown, added at the **end** so formulas and colour rules don't shift. How:
- `copyPaste` with `PASTE_FORMAT` from the last column to the new columns (keeps the header style),
- write the headers, set `numberFormat` DATE and `setDataValidation` ONE_OF_LIST, set the column width.
- Fix typos only with approval. Read the cells back afterwards to confirm. Never touch existing data otherwise.

## Phase 7: The entry page
`assets/entry-page-template.html` is a finished, tested page: big type buttons at the top, fields with tap-to-choose chips for dropdowns, a list of existing record names, date pickers with today filled in, a live email preview, an optional live total for quotes, drafts saved on the device, and **Save as .md**, **Copy text** and a two-tap **Clear** at the bottom right. It works on phones.
1. Copy it and fill the `CONFIG` and `KINDS` block at the top of the script **from this person's Phase 0 context summary**: title, second-language line, tag, record label, their existing names, and one kind per email type with their fields and choice lists. Replace every value from the example; none of it should remain unless it's truly theirs. Also remove the example's `CAP`/`PF` lists if unused, and update `<title>` and the `claude:search` meta tag to match. If a needed answer is missing, ask for it rather than guessing.
2. Check the artifact types first (`list_types`). A form like this has no ready-made type, so publish it as a hand-built page with `publish_files`.
3. Downloads are blocked in artifact pages unless declared. Publish first, then call `declare_capabilities` with `{downloads: true}`. The page already calls `claude.use("downloads")` and falls back to Copy text.
4. Test it headless (Playwright + Chrome): no page errors, the preview text is right, it fits a 390px-wide phone screen.
5. Tell them how to open it on a phone: the Claude app → the chat → tap the card, or open the link in a phone browser and add it to the home screen.
Without the artifact tools, send the HTML file instead. It still works opened in a browser, with Copy text as the way out.

## Phase 8: Test with one real email
Ask them to fill the page and email the .md file to themselves. Then:
- `search_threads` with `subject:<TAG> newer_than:1d` → `get_message` → `download_gmail_attachment` → read the file.
- Show the exact row(s) you **would** write. Don't write test data. Note what you learned (for example: "the subject only needs to start with the tag; the attachment is the source").

## Phase 9: Go live
1. Create the Gmail label `<TAG>-Logged` (`create_label`). Put it on the test email so it never gets logged.
2. Fill `references/rulebook-template.md` with everything agreed.
3. Create the scheduled tasks with `references/scheduled-task-prompts.md`. Each prompt is standalone and contains the full rulebook. Use cron with `CRON_TZ=<zone>`, check the weekday numbers, push notifications for phone briefs, and none for the email run. They run in the cloud, so the person's computer can be off. Say so, and say what approval setting the tasks got.
4. Save the rulebook as their own skill with `propose_skills` (SKILL.md only), so chat notes, and Claude Duet if they use it, follow the same rules. Duet uses the same skills and connectors.
5. Memory: if their memory setting is off, point them to Settings → Your Claude → Memory, and give them a short paste-ready memory note about the setup.
6. Finish with a short summary table: time → what happens → where they see it. Add the first run time, and anything still open.

## Optional extras people asked for
- **Overview picture (PNG):** build a one-page HTML infographic (four steps: You send → Claude checks rules → Sheet updated → You get a brief, plus "Still open") and screenshot it with Playwright at 1600px wide. If they can't see an inline image, re-send it as a downloadable attachment.
- **Handover context file:** a .md file covering the whole session in order (business, sheet findings, decisions, formats, page, test, schedule, rules, open items, before → after), so a colleague can hand it to their own Claude, for example to write a LinkedIn post. Warn them to keep real contacts out of anything public.
- **Sharing the chat:** Share in the top right → invite by email (view-only snapshot), or "Anyone at <organization>". Shared chats don't share their sheet or page.

## Pitfalls seen in practice
- A folder link given instead of the file link; the built-in browser not signed in. Ask them to sign in, and never type their password.
- Follow-up dates written as words ("Tomorrow") break counters and colour rules. Always write real dates.
- Formulas present only in the first data row. Write them into every new row.
- The test email's subject didn't follow the format ("FAB VISIT draft"). Read the attachment's own Subject line.
- Inline images not shown in some apps. Send files as attachments.
- Weekends differ by country (for example Friday–Saturday). Confirm the days.
- Don't create duplicate scheduled tasks. Check existing ones first.
