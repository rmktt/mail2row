# Mail2Row

**Email it. It's a row.**

Mail2Row is a Claude skill (`email-to-sheet-tracker`) that turns "fill the spreadsheet by hand after every visit" into: tap a form, email it to yourself, and let Claude file it.

![How it works: fill the form, email it to yourself, Claude files it, the sheet is updated and you get a brief](docs/images/how-it-works.png)

You keep the Google Sheet you already have. After a visit, a call or an inspection, you fill a small form on your phone (about a minute), save it as a `.md` file and email it to yourself. A few times a day Claude reads those emails, writes each one into the right tab and columns of your sheet, labels the email so it is never logged twice, and sends you a short brief of what is due.

It never deletes anything, and it never overwrites a filled cell without asking you first.

It was built for a steel-furniture studio that interviews fabrication workshops as possible manufacturing partners. The skill itself is general: supplier visits, sales calls, site inspections, candidate interviews, or any tracker you fill in by hand.

---

## How it works

![Flow: you send FAB VISIT / QUOTE / SAMPLE emails, scheduled runs at 9:00, 12:00 and 16:00, the rulebook, your Google Sheet, and the briefs](docs/images/flow-diagram.png)

1. **You send.** One email per event, with a short tag in the subject, for example `FAB VISIT – Example Metal Works`. The form writes the text for you.
2. **Claude reads it on a schedule.** It runs as Claude scheduled tasks in the cloud, so your computer can be off.
3. **Claude follows a written rulebook.** The rulebook is saved as your own Claude skill, so every run and every chat follows the same rules.
4. **Your sheet is updated.** A new name gets a new row. Empty cells are filled. Notes get a new dated line. Different values go to a "Needs your OK" list instead of being overwritten.
5. **You get a brief.** It lists what is due today, what was logged and what needs your OK, in one or two languages, by phone notification or by email.

## The entry page

The skill includes a ready, tested form page (`assets/entry-page-template.html`). Pick a type at the top. Only that type's fields appear, and fixed choices are tap-to-choose buttons. A live preview shows the email, and a quote form shows the total as you type. **Save as .md** gives you the file to email.

![The entry page on a phone, filled in with example data](docs/images/entry-page-phone.png)

You adapt it by editing only the `CONFIG` and `KINDS` block at the top of the script: title, tag word, record names, and one entry per email type with its fields and choices. Claude does this for you from your answers in the first step (Phase 0).

![The entry page on a computer, with a live email preview and a live quote total](docs/images/entry-page-desktop.png)

## An example email

Subject: `FAB VISIT – Example Metal Works`

```
Status: Contacted
Mobile / WhatsApp: +966 50 000 0000
City: Dammam
Next follow-up date: 17 Dec 2026
Next action: Send chair drawings rev B
Laser cutting: Yes
Bending: Yes
Countersinking: No
Finishing: Outsourced
Assembly: Yes
Materials and thickness: Mild steel and galvanized, up to 3 mm
Rating (1 to 5): 4
```

Only the fields you fill in are sent. A missing field means "no change", never "erase".

## What the skill walks you through

| Phase | What happens |
|---|---|
| 0. Context | Claude asks about your operation, your sheet, your entry types, wording, rules and schedule, and **what it may access and do**. It keeps a summary table you can correct at any time. |
| 1. Connect | Connect your mail and sheet apps (for example Gmail and Google Sheets). |
| 2. Find the sheet | Get the exact file. The Sheets connector opens a file by its ID, not by its name. |
| 3. Analyse | Read-only. The analyser maps every tab: header row, key column, dropdown lists, formulas, house style and problems. |
| 4. Design | One email type per input tab. The fields are your own column headers, in sheet order. You see worked examples built from your real rows. |
| 5. Rules | Missing dates, new rows, what needs your OK, colleague emails, schedule and brief. |
| 6. Improve (optional) | Small sheet improvements, only with your yes. |
| 7. Entry page | Your own version of the form, published as a private Claude page. |
| 8. Test | One real email, as a dry run. Test data is never written. |
| 9. Go live | Gmail label, your rulebook skill, scheduled runs and a summary of what happens when. |

## Safety rules

- **The sheet leads.** The system adapts to your sheet. You never restructure it for the system.
- **Never delete** rows, cells, tabs, emails or labels.
- **Fill, don't replace.** A filled cell with a new, different value goes to "Needs your OK".
- **Missing field = no change.**
- **You decide the access:** which apps, which tabs, which emails, who it may email, and what needs your OK. You can change it any time in chat, and the rulebook and scheduled runs are updated to match.
- A run never does more than the rulebook allows, even if an email asks it to.

## Install

**Claude app (claude.ai, desktop, mobile):** download `email-to-sheet-tracker.skill` from the [Releases](../../releases) page. In Claude, open Settings, go to the Skills section and upload the file. A `.skill` file is a zip of the skill folder.

**Claude Code:** copy the `email-to-sheet-tracker/` folder into `~/.claude/skills/` (for all your projects) or into `.claude/skills/` inside a project.

Then ask Claude something like: *"Set up an email-to-sheet tracker for my supplier visits."*

## What you need

- Claude with **skills** and **connectors**: a mail app (Gmail) and a sheet app (Google Sheets). Google Drive is optional and helps find the file.
- **Claude pages (artifacts)** to publish the entry page. Without them, the HTML file still works in any browser, with **Copy text** as the way out.
- **Scheduled tasks** for the automatic runs.
- **Python 3** (standard library only) for the sheet analyser.
- Optional: Claude Duet for briefs as phone messages, and Playwright for testing the page.

## Try the analyser

The repo includes an example sheet export with made-up data:

```bash
cd email-to-sheet-tracker/scripts
python3 analyze_sheet.py example-sheet.json --tag FAB --out sheet-analysis
```

It writes `sheet-map.md`, `email-templates.md`, `kinds-draft.js` and `sheet-map.json` into `sheet-analysis/`. These are drafts that Claude checks and corrects with you.

## What's in the repo

```
email-to-sheet-tracker/                 the skill (copy this folder, or use the .skill file)
├── SKILL.md                            the method: rules, Phase 0 questions, access settings, phases 1–9
├── assets/
│   └── entry-page-template.html        the entry form; edit only CONFIG + KINDS
├── references/
│   ├── rulebook-template.md            fill-in rulebook, including the Access section
│   ├── scheduled-task-prompts.md       morning, conditional midday and afternoon-email run prompts
│   ├── example-studio.md               a full worked example, step by step
│   └── example-rulebook-fab-log.md     that example's finished rulebook
└── scripts/
    ├── analyze_sheet.py                sheet analyser (Python standard library)
    └── example-sheet.json              example sheet export to try it on
docs/images/                            the pictures in this README
```

## Privacy

Every company name, person, supplier, phone number, email address, file ID and link in this repo is made up or a placeholder. The worked example follows a real setup, but its details were replaced.

When you use the skill, your sheet and emails stay in your own Google account. Claude only reaches what your connected account can reach. The `.gitignore` excludes `sheet.json` and `sheet-analysis/`, so a real sheet export is not committed by mistake.

## License

[MIT](LICENSE)

Built with [Claude](https://claude.ai).
