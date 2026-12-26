#!/usr/bin/env python3
"""Daily LeetCode practice list: fetch, save, render as checkboxes, record.

  daily.py config [KEY=VALUE...]  show or set weekday, weekend, max, lang
  daily.py fetch                 today's challenge, budget, candidates, history
  daily.py info SLUG...          look up problems by slug
  daily.py save < plan.json      check and save a day's list
  daily.py render DATE           HTML checkbox list for the chat widget
  daily.py done DATE [ID[:MIN]...]  set exactly which problems are done
  daily.py stats                 completion and actual vs estimated time

plan.json: {"date": "YYYY-MM-DD", "problems": [{"slug", "minutes", "why"}]}
The daily challenge comes first. Settings and the log are saved in
~/.leetcode-coach, or in $LEETCODE_COACH_HOME if it is set.
"""
import datetime as dt
import html
import json
import os
import re
import subprocess
import sys

HOME = os.path.expanduser(os.environ.get("LEETCODE_COACH_HOME", "~/.leetcode-coach"))
LOG = os.path.join(HOME, "daily-log.json")
CONFIG = os.path.join(HOME, "daily-config.json")
DEFAULTS = {"weekday": 60, "weekend": 90, "max": 5, "lang": "en"}
TEXT = {
    "en": {"list": "LeetCode practice list", "daily": "Daily challenge",
           "done": "Done", "about": "~{} min", "actual": "Took", "unit": "min",
           "actual_for": "actual minutes", "button": "Record progress",
           "sum": "Done {done}/{count} · about {total} min, budget {budget}",
           "bad": "Enter whole minutes from 1 to 600",
           "send": "Record LeetCode {date} done: ", "none": "none"},
    "zh-TW": {"list": "LeetCode 練習清單", "daily": "每日挑戰",
              "done": "完成", "about": "約 {} 分", "actual": "實際花了", "unit": "分",
              "actual_for": "實際分鐘", "button": "記錄完成",
              "sum": "完成 {done}/{count} 題 · 預估共 {total} 分，今日預算 {budget} 分",
              "bad": "實際時間請填 1 到 600 的整數",
              "send": "記錄 LeetCode {date} 完成：", "none": "無"},
}
FIELDS = ("questionFrontendId title titleSlug difficulty isPaidOnly "
          "topicTags { name }")


def gql(query, variables=None):
    body = json.dumps({"query": query, "variables": variables or {}})
    out = subprocess.run(
        ["curl", "-sS", "--fail", "-m", "20", "--retry", "2",
         "https://leetcode.com/graphql",
         "-H", "Content-Type: application/json",
         "-H", "Referer: https://leetcode.com", "-d", body],
        capture_output=True, text=True)
    if out.returncode:
        sys.exit("LeetCode request failed: " + out.stderr.strip())
    data = json.loads(out.stdout)
    if data.get("errors"):
        sys.exit("LeetCode error: " + json.dumps(data["errors"])[:300])
    return data["data"]


def clean(q):
    return {"id": q["questionFrontendId"], "title": q["title"],
            "slug": q["titleSlug"], "difficulty": q["difficulty"],
            "paid": q["isPaidOnly"],
            "tags": [t["name"] for t in q["topicTags"]],
            "url": f"https://leetcode.com/problems/{q['titleSlug']}/"}


def info(slugs):
    if not slugs:
        return []
    names = [f"$s{i}: String!" for i in range(len(slugs))]
    parts = [f"q{i}: question(titleSlug: $s{i}) {{ {FIELDS} }}"
             for i in range(len(slugs))]
    data = gql(f"query({', '.join(names)}) {{ {' '.join(parts)} }}",
               {f"s{i}": s for i, s in enumerate(slugs)})
    return [clean(data[f"q{i}"]) if data[f"q{i}"] else {"slug": s, "missing": True}
            for i, s in enumerate(slugs)]


def read_json(path):
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path, data):
    os.makedirs(HOME, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2, sort_keys=True)
    os.replace(tmp, path)


def load():
    return read_json(LOG)


def store(log):
    write_json(LOG, log)


def settings():
    return {**DEFAULTS, **read_json(CONFIG)}


def budget(date):
    weekend = dt.date.fromisoformat(date).weekday() >= 5
    return settings()["weekend" if weekend else "weekday"]


def profile_solved():
    """Problem numbers the coach profile lists as solved."""
    try:
        with open(os.path.join(HOME, "config"), encoding="utf-8") as f:
            path = f.read().strip().partition("=")[2]
        if path == "none":
            return set()
        with open(os.path.expanduser(path), encoding="utf-8") as f:
            rows = f.read().splitlines()
    except OSError:
        return set()
    found = set()
    for row in rows:
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        if len(cells) >= 4 and cells[3].lower().startswith("yes"):
            m = re.match(r"\[?(\d+)", cells[1])
            if m:
                found.add(m.group(1))
    return found


def solved(log):
    return profile_solved() | {p["id"] for d in log.values()
                               for p in d["problems"] if p["done"]}


def cmd_config(args):
    new = settings()
    for a in args:
        key, _, value = a.partition("=")
        if key not in DEFAULTS:
            sys.exit(f"Unknown setting: {key} (use {', '.join(DEFAULTS)})")
        if key == "lang":
            if value not in TEXT:
                sys.exit(f"lang must be one of: {', '.join(TEXT)}")
            new[key] = value
        else:
            if not value.isdecimal() or int(value) < 1:
                sys.exit(f"{key} must be a whole number above 0")
            new[key] = int(value)
    if args:
        write_json(CONFIG, new)
    show(new)


def cmd_fetch():
    c = gql("query { activeDailyCodingChallengeQuestion { date question { "
            + FIELDS + " similarQuestions } } }")["activeDailyCodingChallengeQuestion"]
    log, date = load(), c["date"]
    similar = json.loads(c["question"]["similarQuestions"] or "[]")
    recent = {d: [{k: p.get(k) for k in ("id", "title", "difficulty", "minutes",
                                         "actual", "done")}
                  for p in log[d]["problems"]] for d in sorted(log)[-14:]}
    show({"date": date, "budget_minutes": budget(date),
          "max_problems": settings()["max"], "already_saved": date in log,
          "daily": clean(c["question"]),
          "similar": info([s["titleSlug"] for s in similar]),
          "solved_ids": sorted(solved(log), key=int), "recent": recent})


def cmd_save():
    plan = json.load(sys.stdin)
    date, items = plan["date"], plan["problems"]
    total = sum(int(p["minutes"]) for p in items)
    limit = settings()["max"]
    if not 1 <= len(items) <= limit:
        sys.exit(f"Need 1-{limit} problems, got {len(items)}")
    if any(int(p["minutes"]) <= 0 for p in items):
        sys.exit("Minutes must be positive")
    if len({p["slug"] for p in items}) != len(items):
        sys.exit("Duplicate problem")
    # The daily challenge stays even when it fills the whole budget by itself.
    if total > budget(date) and len(items) > 1:
        sys.exit(f"Total {total} min is over the {budget(date)} min budget")
    log = load()
    found, seen = info([p["slug"] for p in items]), solved(log)
    old = {p["id"]: p for p in log.get(date, {}).get("problems", [])}
    out = []
    for i, (p, q) in enumerate(zip(items, found)):
        if q.get("missing"):
            sys.exit(f"No such problem: {p['slug']}")
        if q["paid"] and i:
            sys.exit(f"Paid-only problem: {q['id']} {q['title']}")
        if i and q["id"] in seen and q["id"] not in old:
            sys.exit(f"Already solved: {q['id']} {q['title']}")
        prev = old.get(q["id"], {})
        out.append({**q, "daily": i == 0, "minutes": int(p["minutes"]),
                    "why": p.get("why", ""), "actual": prev.get("actual"),
                    "done": prev.get("done", i == 0 and q["id"] in seen)})
    log[date] = {"budget": budget(date), "problems": out}
    store(log)
    print(f"Saved {date}: {len(out)} problems, {total}/{budget(date)} min")


def day(log, date):
    if date not in log:
        sys.exit(f"No list saved for {date}")
    return log[date]


def cmd_render(date):
    d = day(load(), date)
    e = html.escape
    t = TEXT[settings()["lang"]]
    names = {"Easy": "success", "Medium": "warning", "Hard": "danger"}
    rows = []
    for p in d["problems"]:
        color = names[p["difficulty"]]
        label = t["daily"] + " · " if p["daily"] else ""
        rows.append(f'''<div style="display:flex;align-items:flex-start;gap:12px;padding:12px 0;border-bottom:0.5px solid var(--border)">
<input type="checkbox" class="lc" id="lc{p["id"]}" value="{p["id"]}" aria-label="{t["done"]}: {e(p["title"])}" style="margin-top:6px"{" checked" if p["done"] else ""}>
<div style="flex:1;min-width:0"><a href="{e(p["url"])}">{p["id"]}. {e(p["title"])}</a>
<div style="font-size:13px;color:var(--text-secondary)">{label}{e(p["why"])}</div>
<div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin-top:8px;font-size:13px">
<span style="font-size:12px;padding:2px 8px;border-radius:var(--radius);background:var(--bg-{color});color:var(--text-{color})">{p["difficulty"]}</span>
<span style="white-space:nowrap">{t["about"].format(p["minutes"])}</span>
<span style="display:flex;align-items:center;gap:6px;white-space:nowrap"><label for="t{p["id"]}">{t["actual"]}</label>
<input type="number" inputmode="numeric" min="1" max="600" step="1" id="t{p["id"]}" value="{p["actual"] or ""}" placeholder="{p["minutes"]}" aria-label="{e(p["title"])}: {t["actual_for"]}" data-share-edit="minutes-{p["id"]}" style="width:72px">{t["unit"]}</span>
</div></div></div>''')
    total = sum(p["minutes"] for p in d["problems"])
    line = t["sum"].format(done="#", count=len(d["problems"]), total=total,
                           budget=d["budget"])
    print(f'''<h2 class="sr-only">{date} {t["list"]}</h2>
{"".join(rows)}
<div style="display:flex;align-items:center;gap:12px;padding:12px 0">
<span id="sum" aria-live="polite" aria-atomic="true" style="flex:1;font-size:13px;color:var(--text-secondary)"></span>
<button id="rec">{t["button"]} ↗</button></div>
<script>
const boxes=[...document.querySelectorAll('.lc')],sum=document.getElementById('sum');
function upd(){{const d=boxes.filter(b=>b.checked);
sum.textContent={json.dumps(line, ensure_ascii=False)}.replace('#',d.length);}}
boxes.forEach(b=>{{b.onchange=upd;const t=document.getElementById('t'+b.value);
t.oninput=()=>{{if(t.value){{b.checked=true;upd();}}}};}});
document.getElementById('rec').onclick=()=>{{
const bad=boxes.map(b=>document.getElementById('t'+b.value)).find(t=>!t.checkValidity());
if(bad){{sum.textContent={json.dumps(t["bad"], ensure_ascii=False)};bad.focus();return;}}
const ids=boxes.filter(b=>b.checked).map(b=>{{const t=document.getElementById('t'+b.value).value;return b.value+(t?':'+t:'');}});
sendPrompt({json.dumps(t["send"].format(date=date), ensure_ascii=False)}+(ids.join(' ')||{json.dumps(t["none"], ensure_ascii=False)}));}};
upd();
</script>''')


def cmd_done(date, args):
    log = load()
    d, marks = day(log, date), {}
    for a in args:
        m = re.fullmatch(r"(\d+)(?::(\d+))?", a)
        if not m or (m.group(2) and not 1 <= int(m.group(2)) <= 600):
            sys.exit(f"Bad entry: {a} (use ID or ID:MINUTES)")
        marks[m.group(1)] = int(m.group(2)) if m.group(2) else None
    unknown = set(marks) - {p["id"] for p in d["problems"]}
    if unknown:
        sys.exit(f"Not on the {date} list: {', '.join(sorted(unknown))}")
    for p in d["problems"]:
        p["done"] = p["id"] in marks
        p["actual"] = (marks[p["id"]] or p["actual"]) if p["done"] else None
        if p["done"]:
            p.setdefault("done_on", dt.date.today().isoformat())
        else:
            p.pop("done_on", None)
    store(log)
    for p in d["problems"]:
        t = f", actual {p['actual']}" if p["actual"] else ""
        print(f"[{'x' if p['done'] else ' '}] {p['id']}. {p['title']} (est {p['minutes']}{t})")


def cmd_stats():
    ps = [p for d in load().values() for p in d["problems"]]
    show({"assigned": len(ps), "done": sum(p["done"] for p in ps), "timing": {
        k: {"timed": len(t), "avg_estimate": round(sum(p["minutes"] for p in t) / len(t)),
            "avg_actual": round(sum(p["actual"] for p in t) / len(t))}
        for k in ("Easy", "Medium", "Hard")
        if (t := [p for p in ps if p["difficulty"] == k and p["actual"]])}})


def show(x):
    print(json.dumps(x, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    cmd, args = (sys.argv[1:2] or [""])[0], sys.argv[2:]
    if cmd == "config":
        cmd_config(args)
    elif cmd == "fetch":
        cmd_fetch()
    elif cmd == "info":
        show(info(args))
    elif cmd == "save":
        cmd_save()
    elif cmd == "render" and args:
        cmd_render(args[0])
    elif cmd == "done" and args:
        cmd_done(args[0], args[1:])
    elif cmd == "stats":
        cmd_stats()
    else:
        sys.exit(__doc__)
