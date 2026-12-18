"""Build and validate the list of advertising rules by regulated sector.

Reads data/regras.json (the only source of truth) and:

- validates every sector and rule (unique id, required fields, allowed
  status values, every topic present, notes in three languages);
- writes data/regras.csv (one row per sector and topic) and
  data/normas.csv (one row per norm);
- rewrites the generated blocks inside README.md, README.pt-BR.md and
  README.es.md, between the markers <!-- BEGIN:<name> --> and <!-- END:<name> -->.

Usage:
    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if anything is out of date

Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "regras.json"
RULES_CSV = ROOT / "data" / "regras.csv"
NORMS_CSV = ROOT / "data" / "normas.csv"
READMES = {"en": ROOT / "README.md", "pt": ROOT / "README.pt-BR.md", "es": ROOT / "README.es.md"}
LANGS = ("en", "pt", "es")

STATUS = {
    "allowed": {"en": "Allowed", "pt": "Permitido", "es": "Permitido"},
    "conditional": {"en": "With conditions", "pt": "Com condições", "es": "Con condiciones"},
    "forbidden": {"en": "Forbidden", "pt": "Vedado", "es": "Prohibido"},
    "silent": {"en": "Not addressed", "pt": "Não tratado", "es": "No tratado"},
    "required": {"en": "Required", "pt": "Obrigatório", "es": "Obligatorio"},
}
KIND = {
    "law": {"en": "Law and regulation", "pt": "Lei e regulamento", "es": "Ley y reglamento"},
    "self": {"en": "Self-regulation", "pt": "Autorregulação", "es": "Autorregulación"},
    "mixed": {"en": "Law and self-regulation", "pt": "Lei e autorregulação", "es": "Ley y autorregulación"},
}
REQUIRED = ("id", "name", "regulator", "kind", "covers", "norms", "rules", "seo_notes", "checked")

HEAD = {
    "matrix_first": {"en": "Sector", "pt": "Setor", "es": "Sector"},
    "norms": {
        "en": "| Sector | Regulator | Type | Norms in force | Checked |",
        "pt": "| Setor | Quem regula | Tipo | Normas em vigor | Conferido em |",
        "es": "| Sector | Quién regula | Tipo | Normas vigentes | Verificado el |",
    },
    "rules": {
        "en": "| Topic | Status | What the norm says | Reference |",
        "pt": "| Tema | Situação | O que a norma diz | Referência |",
        "es": "| Tema | Situación | Qué dice la norma | Referencia |",
    },
    "covers": {"en": "What it covers", "pt": "O que cobre", "es": "Qué cubre"},
    "norm_list": {"en": "Norms checked", "pt": "Normas conferidas", "es": "Normas verificadas"},
    "seo": {"en": "In practice for SEO", "pt": "Na prática, para SEO", "es": "En la práctica, para SEO"},
    "learn": {
        "en": "Learn more (Brazilian Portuguese)",
        "pt": "Saiba mais",
        "es": "Más información (en portugués de Brasil)",
    },
    "checked": {"en": "Checked on", "pt": "Conferido em", "es": "Verificado el"},
    "excluded": {
        "en": "| Norm | Why it is not in the list |",
        "pt": "| Norma | Por que ficou de fora |",
        "es": "| Norma | Por qué quedó fuera |",
    },
}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def check_text(where: str, obj: dict) -> None:
    for lang in LANGS:
        if not obj.get(lang):
            fail(f"{where}: missing text in {lang}")
        if "|" in obj[lang]:
            fail(f"{where}: text in {lang} contains a pipe")


def slug(text: str) -> str:
    """Anchor GitHub generates for a heading."""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    topics = data["topics"]
    for key, label in topics.items():
        check_text(f"topic {key}", label)
    seen: set[str] = set()
    anchors: dict[str, set[str]] = {lang: set() for lang in LANGS}
    for s in data["sectors"]:
        sid = s.get("id", "?")
        for key in REQUIRED:
            if key not in s:
                fail(f"{sid}: missing field {key}")
        if sid in seen:
            fail(f"duplicate id {sid}")
        seen.add(sid)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", sid):
            fail(f"{sid}: id must be kebab-case")
        check_text(f"{sid} name", s["name"])
        check_text(f"{sid} covers", s["covers"])
        for lang in LANGS:
            a = slug(s["name"][lang])
            if a in anchors[lang]:
                fail(f"{sid}: duplicate heading in {lang}")
            anchors[lang].add(a)
        if s["kind"] not in KIND:
            fail(f"{sid}: kind {s['kind']!r} not in {sorted(KIND)}")
        if not s["norms"]:
            fail(f"{sid}: at least one norm is required")
        for n in s["norms"]:
            for key in ("title", "url", "scope"):
                if key not in n:
                    fail(f"{sid}: norm missing field {key}")
            if not re.match(r"https?://", n["url"]):
                fail(f"{sid}: norm url must start with http")
            if "|" in n["title"]:
                fail(f"{sid}: norm title contains a pipe")
            check_text(f"{sid} norm {n['title']}", n["scope"])
        for t in topics:
            if t not in s["rules"]:
                fail(f"{sid}: missing rule for topic {t}")
        for t, r in s["rules"].items():
            if t not in topics:
                fail(f"{sid}: topic {t!r} not declared")
            if r.get("status") not in STATUS:
                fail(f"{sid}/{t}: status {r.get('status')!r} not in {sorted(STATUS)}")
            if "ref" not in r:
                fail(f"{sid}/{t}: missing ref")
            if "|" in r["ref"]:
                fail(f"{sid}/{t}: ref contains a pipe")
            check_text(f"{sid}/{t} note", r.get("note", {}))
        if not s["seo_notes"]:
            fail(f"{sid}: at least one SEO note is required")
        for i, note in enumerate(s["seo_notes"]):
            check_text(f"{sid} seo note {i + 1}", note)
        if s.get("learn_more") and not s["learn_more"].startswith("https://"):
            fail(f"{sid}: learn_more must start with https://")
    for e in data["excluded"]:
        if "|" in e["name"]:
            fail(f"excluded {e['name']}: name contains a pipe")
        check_text(f"excluded {e['name']}", e["reason"])
    return data


def build_rules_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["sector_id", "sector", "regulator", "topic", "status", "reference",
                "note_pt", "note_en", "note_es", "norms", "checked"])
    for s in data["sectors"]:
        norms = " ; ".join(n["url"] for n in s["norms"])
        for t in data["topics"]:
            r = s["rules"][t]
            w.writerow([s["id"], s["name"]["pt"], s["regulator"], t, r["status"], r["ref"],
                        r["note"]["pt"], r["note"]["en"], r["note"]["es"], norms, s["checked"]])
    return buf.getvalue()


def build_norms_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["sector_id", "sector", "regulator", "kind", "norm", "url",
                "scope_pt", "scope_en", "scope_es", "checked"])
    for s in data["sectors"]:
        for n in s["norms"]:
            w.writerow([s["id"], s["name"]["pt"], s["regulator"], s["kind"], n["title"], n["url"],
                        n["scope"]["pt"], n["scope"]["en"], n["scope"]["es"], s["checked"]])
    return buf.getvalue()


def blocks(data: dict, lang: str) -> dict[str, str]:
    out: dict[str, str] = {}
    topics = data["topics"]

    head = f"| {HEAD['matrix_first'][lang]} | " + " | ".join(t[lang] for t in topics.values()) + " |"
    lines = [head, "|" + "---|" * (len(topics) + 1)]
    for s in data["sectors"]:
        cells = [STATUS[s["rules"][t]["status"]][lang] for t in topics]
        lines.append(f"| [{s['name'][lang]}](#{slug(s['name'][lang])}) | " + " | ".join(cells) + " |")
    out["matrix"] = "\n".join(lines)

    lines = [HEAD["norms"][lang], "|---|---|---|---|---|"]
    for s in data["sectors"]:
        norms = "; ".join(f"[{n['title']}]({n['url']})" for n in s["norms"])
        lines.append(f"| {s['name'][lang]} | {s['regulator']} | {KIND[s['kind']][lang]} | {norms} | {s['checked']} |")
    out["norms"] = "\n".join(lines)

    parts: list[str] = []
    for s in data["sectors"]:
        parts += [f"### {s['name'][lang]}", "", f"**{HEAD['covers'][lang]}:** {s['covers'][lang]}", ""]
        parts += [f"**{HEAD['norm_list'][lang]}**", ""]
        for n in s["norms"]:
            parts.append(f"- [{n['title']}]({n['url']}): {n['scope'][lang]}")
        parts += ["", HEAD["rules"][lang], "|---|---|---|---|"]
        for t, label in topics.items():
            r = s["rules"][t]
            parts.append(f"| {label[lang]} | {STATUS[r['status']][lang]} | {r['note'][lang]} | {r['ref']} |")
        parts += ["", f"**{HEAD['seo'][lang]}**", ""]
        parts += [f"- {note[lang]}" for note in s["seo_notes"]]
        tail = f"{HEAD['checked'][lang]}: {s['checked']}."
        if s.get("learn_more"):
            tail += f" {HEAD['learn'][lang]}: <{s['learn_more']}>"
        parts += ["", tail, ""]
    out["sectors"] = "\n".join(parts).rstrip("\n")

    lines = [HEAD["excluded"][lang], "|---|---|"]
    for e in data["excluded"]:
        lines.append(f"| {e['name']} | {e['reason'][lang]} |")
    out["excluded"] = "\n".join(lines)
    return out


def render_readme(text: str, parts: dict[str, str], path: Path) -> str:
    for name, body in parts.items():
        pattern = re.compile(rf"(<!-- BEGIN:{re.escape(name)} -->\n).*?(<!-- END:{re.escape(name)} -->)", re.S)
        if not pattern.search(text):
            fail(f"{path.name}: markers for {name} not found")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    return text


def main() -> None:
    check = "--check" in sys.argv
    data = load()
    outputs = {RULES_CSV: build_rules_csv(data), NORMS_CSV: build_norms_csv(data)}
    for lang, path in READMES.items():
        outputs[path] = render_readme(path.read_text(encoding="utf-8"), blocks(data, lang), path)
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    n_rules = len(data["sectors"]) * len(data["topics"])
    print(f"ok: {len(data['sectors'])} sectors, {n_rules} rules, {len(data['excluded'])} excluded"
          + ("" if check else f", updated: {', '.join(stale) or 'nothing'}"))


if __name__ == "__main__":
    main()
