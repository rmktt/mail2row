#!/usr/bin/env python3
"""
analyze_sheet.py: read an existing spreadsheet's structure and draft everything
the email-to-sheet tracker needs: a sheet map, email templates, write rules and
the entry page's KINDS config.

INPUT: the JSON returned by the Google Sheets connector's get_spreadsheet, called with
  includeGridData: true
  ranges: ["<Tab>!A1:AZ60", ...]            (one range per tab; 60 rows is enough)
  fields: ["properties.title","properties.timeZone","namedRanges",
           "sheets.properties","sheets.merges","sheets.conditionalFormats",
           "sheets.protectedRanges","sheets.charts.chartId",
           "sheets.data.startRow","sheets.data.startColumn",
           "sheets.data.rowData.values.userEnteredValue",
           "sheets.data.rowData.values.effectiveValue",
           "sheets.data.rowData.values.formattedValue",
           "sheets.data.rowData.values.dataValidation",
           "sheets.data.rowData.values.userEnteredFormat.numberFormat",
           "sheets.data.rowData.values.hyperlink"]
Save that result as JSON (a wrapper like {"content": {...}} is fine).

USAGE:  python3 analyze_sheet.py sheet.json [--tag FAB] [--out outdir]
        (try it: python3 analyze_sheet.py example-sheet.json --tag FAB)
OUTPUT: outdir/sheet-map.md, outdir/email-templates.md, outdir/kinds-draft.js, outdir/sheet-map.json
Everything is a DRAFT: confirm it with the person before building.
"""
import json, re, sys, argparse, os
from collections import Counter

def col_letter(i):
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s

def cell_text(c):
    if not c: return ""
    if "formattedValue" in c: return str(c["formattedValue"]).strip()
    uv = c.get("userEnteredValue") or {}
    for k in ("stringValue", "numberValue", "boolValue"):
        if k in uv: return str(uv[k]).strip()
    return ""

def is_formula(c): return bool(c and (c.get("userEnteredValue") or {}).get("formulaValue"))
def formula(c): return (c.get("userEnteredValue") or {}).get("formulaValue", "")

NAME_HINTS = {
    "key": ["name", "supplier", "vendor", "client", "customer", "company", "site", "project", "candidate", "account", "store", "item", "product"],
    "status": ["status", "stage", "decision", "state", "result", "outcome", "priority"],
    "next": ["next", "follow", "due", "deadline", "action", "reminder", "recheck", "valid until", "expiry"],
    "notes": ["note", "comment", "remark", "observation", "impression", "details", "description", "summary", "corrective"],
    "last": ["last contact", "last visit", "updated", "last update", "last seen"],
    "contact": ["phone", "mobile", "whatsapp", "email", "e-mail", "website", "url", "address", "location", "map", "city", "contact"],
    "date": ["date", "on", "when", "day"],
    "money": ["price", "cost", "amount", "total", "sar", "usd", "eur", "aed", "budget", "fee", "value", "revenue"],
    "rating": ["rating", "score", "grade", "rank", "stars"],
    "link": ["link", "url", "photo", "file", "attachment", "drive", "pdf"],
    "person": ["by", "owner", "inspector", "assignee", "responsible", "rep", "agent", "who"],
}
def hint(name, kind):
    n = name.lower()
    return any(h in n for h in NAME_HINTS[kind])

def header_score(row, next_rows):
    texts = [cell_text(c) for c in row]
    strings = [t for t in texts if t and not re.fullmatch(r"[-\d.,:/ %]+", t)]
    if len(strings) < 2: return -1
    short = sum(1 for t in strings if len(t) <= 40)
    formulas = sum(1 for c in row if is_formula(c))
    below_val = sum(1 for r in next_rows for c in r if c and c.get("dataValidation"))
    below_fill = sum(1 for r in next_rows for c in r if cell_text(c))
    uniq = len(set(strings)) == len(strings)
    return short * 2 + (3 if uniq else 0) + min(below_val, 10) + min(below_fill, 10) * 0.3 - formulas * 3

def analyze_tab(sh):
    p = sh.get("properties", {})
    title = p.get("title", "?")
    gp = p.get("gridProperties", {})
    data = (sh.get("data") or [{}])[0]
    start_row = data.get("startRow", 0)
    start_col = data.get("startColumn", 0)
    rows = [r.get("values", []) for r in data.get("rowData", [])]
    width = max((len(r) for r in rows), default=0)
    rows = [r + [{}] * (width - len(r)) for r in rows]
    out = {"tab": title, "sheetId": p.get("sheetId"), "hidden": p.get("hidden", False),
           "frozenRows": gp.get("frozenRowCount", 0), "rowCount": gp.get("rowCount"),
           "charts": len(sh.get("charts", []) or []), "merges": len(sh.get("merges", []) or []),
           "protected": len(sh.get("protectedRanges", []) or []), "columns": [], "notes": []}
    if not rows:
        out["role"] = "empty"; return out

    # header detection
    best, best_i = -1, 0
    for i in range(min(20, len(rows))):
        s = header_score(rows[i], rows[i + 1:i + 6])
        if out["frozenRows"] and i == out["frozenRows"] - 1 - start_row: s += 3
        if s > best: best, best_i = s, i
    hdr = best_i
    out["headerRow"] = start_row + hdr + 1
    out["firstDataRow"] = start_row + hdr + 2
    banner = rows[:hdr]
    out["bannerRows"] = f"1–{start_row + hdr}" if hdr else "none"
    out["bannerText"] = [t for r in banner for t in (cell_text(c) for c in r) if t][:12]
    counters = [formula(c) for r in banner for c in r if is_formula(c)]
    out["counterFormulas"] = counters[:10]

    body = rows[hdr + 1:]
    # trim fully empty trailing rows (keep rows that only have validation for typing)
    filled_rows = [r for r in body if any(cell_text(c) for c in r)]
    out["filledDataRows"] = len(filled_rows)

    headers = [cell_text(c) for c in rows[hdr]]
    for j, name in enumerate(headers):
        if not name: continue
        cells = [r[j] for r in body]
        vals = [cell_text(c) for c in cells if cell_text(c)]
        f_cells = [c for c in cells if is_formula(c)]
        dv = next((c["dataValidation"] for c in cells if c and c.get("dataValidation")), None)
        nf = Counter(((c.get("userEnteredFormat") or {}).get("numberFormat") or {}).get("type") for c in cells if c and (c.get("userEnteredFormat") or {}).get("numberFormat"))
        links = sum(1 for c in cells if c and c.get("hyperlink"))
        col = {"letter": col_letter(start_col + j), "name": name, "filled": len(vals),
               "samples": list(dict.fromkeys(vals))[:3]}
        # type
        if f_cells and (len(f_cells) >= max(1, len(vals)) * 0.5 or not vals):
            col["type"] = "formula"
            f = formula(f_cells[0])
            r0 = start_row + hdr + 2 + [i for i, c in enumerate(cells) if is_formula(c)][0]
            col["formulaTemplate"] = re.sub(rf"(?<=[A-Z]){r0}(?!\d)", "{n}", f)
            col["formulaRows"] = len(f_cells)
        elif dv:
            cond = dv.get("condition", {})
            t = cond.get("type", "")
            vs = [v.get("userEnteredValue", "") for v in cond.get("values", [])]
            if t == "ONE_OF_LIST": col["type"] = "choice"; col["choices"] = vs
            elif t == "ONE_OF_RANGE": col["type"] = "lookup"; col["lookupRange"] = vs[0] if vs else ""
            elif t == "BOOLEAN": col["type"] = "checkbox"
            elif t.startswith("DATE"): col["type"] = "date"
            elif t.startswith("NUMBER"): col["type"] = "number"
            else: col["type"] = "text"
            col["strict"] = dv.get("strict", False)
        elif nf and nf.most_common(1)[0][0] in ("DATE", "DATE_TIME"): col["type"] = "date"
        elif nf and nf.most_common(1)[0][0] in ("CURRENCY", "NUMBER", "PERCENT", "SCIENTIFIC"): col["type"] = "number"
        elif vals and all(re.fullmatch(r"-?[\d,]+(\.\d+)?", v) for v in vals): col["type"] = "number"
        elif vals and all(re.fullmatch(r"\d{1,4}[-/.]\d{1,2}[-/.]\d{1,4}", v) for v in vals): col["type"] = "date"
        elif links or hint(name, "link"): col["type"] = "link"
        elif vals and sum(len(v) for v in vals) / len(vals) > 60 or hint(name, "notes"): col["type"] = "longtext"
        else: col["type"] = "text"
        low = name.lower()
        if col["type"] in ("text", "link") and (re.search(r"\bdate\b", low) or re.search(r"follow|due|deadline|recheck|valid until|expiry|last contact|last visit", low)): col["type"] = "date"
        if col["type"] == "text" and (re.search(r"\b(qty|quantity|days|count|number of|amount|units?)\b", low) or hint(name, "money")) and all(re.fullmatch(r"-?[\d,]+(\.\d+)?", v) for v in vals): col["type"] = "number"
        # text-looking dates (e.g. "Tomorrow") in date columns
        if col["type"] == "date":
            bad = [v for v in vals if not re.search(r"\d", v)]
            if bad: out["notes"].append(f"Column {col['letter']} \"{name}\" is a date column but holds text: {bad[:3]}; counters and reminders on it won't work.")
        out["columns"].append(col)

    cols = out["columns"]
    if not cols:
        out["role"] = "unknown"; return out
    # key column
    def uniq_ratio(c): return (len(set(c["samples"])) / max(1, min(3, c["filled"]))) if c["filled"] else 0
    key = next((c for c in cols if c["type"] in ("text", "lookup") and hint(c["name"], "key")), None) or \
          next((c for c in cols if c["type"] in ("text", "lookup")), cols[0])
    key["isKey"] = True
    out["keyColumn"] = f"{key['letter']} \"{key['name']}\""
    # role
    n_formula = sum(1 for c in cols if c["type"] == "formula")
    has_lookup_key = key["type"] == "lookup"
    has_date = any(c["type"] == "date" for c in cols)
    if n_formula >= len(cols) * 0.6 or (out["charts"] and n_formula):
        out["role"] = "report"   # dashboard / summary: never write
    elif len(cols) == 1 and cols[0]["type"] == "text":
        out["role"] = "list"     # lookup list feeding dropdowns
    elif has_lookup_key or (has_date and out["filledDataRows"] and len(set(r[0] for r in [[cell_text(c) for c in r] for r in filled_rows])) < out["filledDataRows"]):
        out["role"] = "log"      # one row per event; always append
    else:
        out["role"] = "entity"   # one row per thing; update in place
    # write policy per column
    for c in cols:
        if c["type"] == "formula": c["policy"] = "never write; copy formulaTemplate into each new row"
        elif c.get("isKey"): c["policy"] = "identity: match on it; set only on a new row"
        elif out["role"] == "log": c["policy"] = "set on the new row"
        elif c["type"] == "longtext" and hint(c["name"], "notes"): c["policy"] = "append a dated line; never remove text"
        elif hint(c["name"], "status") or hint(c["name"], "next") or hint(c["name"], "rating"): c["policy"] = "may update (status values marked 'needs OK' wait for approval)"
        elif hint(c["name"], "last"): c["policy"] = "update if the new date is later"
        else: c["policy"] = "fill if empty; different value → 'Needs your OK'"
    # house style
    allv = [v for c in cols for v in c["samples"]]
    style = []
    for word in ("Unknown", "N/A", "TBD", "-", "—", "?"):
        if word in allv: style.append(f'unknowns are written "{word}"')
    for sep, label in ((" / ", '" / "'), ("; ", '"; "'), (", ", '", "')):
        if any(sep in v for v in allv if len(v) < 120): style.append(f"lists joined with {label}")
    out["houseStyle"] = style or ["(not enough data to tell; ask)"]
    return out

def analyze(doc, tag):
    d = doc.get("content", doc)
    res = {"title": d.get("properties", {}).get("title", ""), "timeZone": d.get("properties", {}).get("timeZone", ""),
           "namedRanges": [n.get("name") for n in d.get("namedRanges", []) or []], "tabs": []}
    for sh in d.get("sheets", []):
        res["tabs"].append(analyze_tab(sh))
    # links between tabs
    for t in res["tabs"]:
        for c in t.get("columns", []):
            if c.get("lookupRange"):
                m = re.match(r"=?'?([^'!]+)'?!\$?([A-Z]+)", c["lookupRange"])
                if m: c["linksTo"] = f"{m.group(1)} column {m.group(2)}"
    # email types
    inputs = [t for t in res["tabs"] if t.get("role") in ("entity", "log") and not t.get("hidden")]
    for t in inputs:
        word = re.sub(r"[^A-Za-z0-9 ]", "", t["tab"]).strip().upper().split(" ")[0] or "ENTRY"
        word = {"SUPPLIERS": "VISIT", "CLIENTS": "CALL", "CUSTOMERS": "CALL", "QUOTES": "QUOTE", "SAMPLES": "SAMPLE",
                "INSPECTIONS": "INSPECTION", "VISITS": "VISIT", "ORDERS": "ORDER", "CANDIDATES": "INTERVIEW",
                "LEADS": "LEAD", "DEALS": "DEAL", "SITES": "SITE", "ISSUES": "ISSUE", "TASKS": "TASK"}.get(word, word.rstrip("S") or word)
        t["emailType"] = f"{tag} {word}"
    return res

def field_label(c):
    return c["name"]

def render(res, tag):
    md = [f"# Sheet map: {res['title']}", "", f"Time zone in the file: {res['timeZone'] or 'not set'}", ""]
    if res["namedRanges"]: md += [f"Named ranges: {', '.join(res['namedRanges'])}", ""]
    tpl = [f"# Draft email templates ({tag})", "", "Subject: `<TYPE> – <name>`. Write only what you know; empty lines never erase anything.", ""]
    js = ["/* DRAFT generated by analyze_sheet.py: check every field and list with the person */", "const KINDS={"]
    for t in res["tabs"]:
        md += [f"## Tab \"{t['tab']}\": {t.get('role','?')}{' (hidden)' if t.get('hidden') else ''}", ""]
        if t.get("role") in ("empty", "unknown"): md += ["Nothing to map.", ""]; continue
        md += [f"- Header row: {t['headerRow']} · first data row: {t['firstDataRow']} · banner rows: {t['bannerRows']} · frozen rows: {t['frozenRows']}",
               f"- Filled data rows (in the sample read): {t['filledDataRows']} · charts: {t['charts']} · merged areas: {t['merges']} · protected ranges: {t['protected']}",
               f"- Key column: {t.get('keyColumn')}",
               f"- Role meaning: " + {"entity": "one row per thing → update the matching row, add a row for a new name",
                                       "log": "one row per event → always add a new row",
                                       "report": "summary / dashboard → NEVER write here",
                                       "list": "a list that feeds dropdowns → add to it only with approval"}.get(t["role"], "?"),
               f"- House style: {'; '.join(t['houseStyle'])}"]
        if t["bannerText"]: md.append(f"- Banner text: {' | '.join(t['bannerText'])}")
        if t["counterFormulas"]: md.append(f"- Counters (don't touch): {' | '.join(t['counterFormulas'])}")
        md += ["", "| Col | Header | Type | Choices / link / formula | Write policy | Samples |", "|---|---|---|---|---|---|"]
        for c in t["columns"]:
            extra = ", ".join(c.get("choices", [])) or c.get("linksTo", "") or c.get("lookupRange", "") or (f"`{c['formulaTemplate']}` (in {c['formulaRows']} rows)" if c.get("formulaTemplate") else "")
            md.append(f"| {c['letter']} | {c['name']}{' 🔑' if c.get('isKey') else ''} | {c['type']} | {extra} | {c['policy']} | {' · '.join(s[:30] for s in c['samples'])} |")
        if t["notes"]: md += ["", "**Problems noticed (report; change nothing without a yes):**"] + [f"- {n}" for n in t["notes"]]
        for c in t["columns"]:
            if c.get("formulaTemplate") and c.get("formulaRows", 0) < max(2, t["filledDataRows"]):
                md.append(f"- Formula in column {c['letter']} \"{c['name']}\" is in only {c['formulaRows']} row(s): write `{c['formulaTemplate']}` into every new row (n = row number).")
        md.append("")
        if t.get("emailType"):
            fields = [c for c in t["columns"] if c["type"] != "formula" and not c.get("isKey")]
            tpl += [f"## {t['emailType']}: goes to the \"{t['tab']}\" tab", "```"]
            for c in fields:
                opt = f"  ({' / '.join(c['choices'])})" if c.get("choices") else ("  (Yes / No)" if c["type"] == "checkbox" else "")
                tpl.append(f"{field_label(c)}:{opt}")
            tpl += ["```", ""]
            kid = re.sub(r"[^a-z0-9]", "", t["emailType"].split(" ", 1)[1].lower()) or "entry"
            js.append(f'  {kid}:{{tag:CONFIG.TAG_PREFIX+" {t["emailType"].split(" ",1)[1]}",title:"{t["emailType"].split(" ",1)[1].title()}",sub:"→ {t["tab"]} tab",fields:[')
            for c in fields:
                k = json.dumps(field_label(c), ensure_ascii=False)
                if c.get("choices"): js.append(f"    {{k:{k},t:\"chips\",o:{json.dumps(c['choices'], ensure_ascii=False)}}},")
                elif c["type"] == "checkbox": js.append(f"    {{k:{k},t:\"chips\",o:[\"Yes\",\"No\"]}},")
                elif c["type"] == "date": js.append(f"    {{k:{k},t:\"date\"{',today:1' if hint(c['name'],'last') or re.search(r'(quote|inspection|visit|call|entry) date', c['name'].lower()) else ''}}},")
                elif c["type"] == "number": js.append(f"    {{k:{k},t:\"num\"}},")
                elif c["type"] == "longtext": js.append(f"    {{k:{k},t:\"area\"}},")
                else: js.append(f"    {{k:{k},t:\"text\"}},")
            js.append("  ]},")
    js.append("};")
    rules = ["", "## Draft column → field mapping for the rulebook", ""]
    for t in res["tabs"]:
        if t.get("emailType"):
            m = [f"{field_label(c)}→{c['letter']}" for c in t["columns"] if c["type"] != "formula" and not c.get("isKey")]
            key = next(c for c in t["columns"] if c.get("isKey"))
            rules.append(f"- {t['emailType']} → {t['tab']} (match/add on {key['letter']} \"{key['name']}\"; role {t['role']}): " + ", ".join(m))
    return "\n".join(md + rules) + "\n", "\n".join(tpl), "\n".join(js) + "\n"

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("json"); ap.add_argument("--tag", default="LOG"); ap.add_argument("--out", default="sheet-analysis")
    a = ap.parse_args()
    doc = json.load(open(a.json, encoding="utf-8"))
    res = analyze(doc, a.tag.upper())
    os.makedirs(a.out, exist_ok=True)
    md, tpl, js = render(res, a.tag.upper())
    open(os.path.join(a.out, "sheet-map.md"), "w", encoding="utf-8").write(md)
    open(os.path.join(a.out, "email-templates.md"), "w", encoding="utf-8").write(tpl)
    open(os.path.join(a.out, "kinds-draft.js"), "w", encoding="utf-8").write(js)
    json.dump(res, open(os.path.join(a.out, "sheet-map.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(md)
