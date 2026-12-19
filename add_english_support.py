#!/usr/bin/env python3
"""One-time upgrade of scripts/build_research_pages.py (standard library only)."""
import argparse
from pathlib import Path

ENGLISH = r'''
# English generation (uses the same data, sorting and HTML helpers as Japanese).
def localized(data, key, lang="en", default=""):
    if lang == "en":
        return data.get(key + "En") or data.get(key, default)
    return data.get(key, default)


def format_english_date(record_date):
    start_text = record_date["start"]
    if record_date["precision"] == "year":
        return start_text
    months = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
    def md(d):
        return f"{months[d.month - 1]} {d.day}"
    start = date.fromisoformat(start_text)
    if not record_date.get("end"):
        return f"{md(start)}, {start.year}"
    end = date.fromisoformat(record_date["end"])
    if start == end:
        return f"{md(start)}, {start.year}"
    if start.year == end.year and start.month == end.month:
        return f"{md(start)}–{end.day}, {start.year}"
    if start.year == end.year:
        return f"{md(start)}–{md(end)}, {start.year}"
    return f"{md(start)}, {start.year}–{md(end)}, {end.year}"


def english_kind(item):
    if item["type"] == "publication":
        return {"journal-article": "Peer-reviewed article", "commentary": "Commentary",
                "book-chapter": "Book chapter"}.get(item.get("details", {}).get("publicationType"), "Publication")
    return {"conference": "Conference", "press-release": "Press release",
            "patent": "Patent information", "news": "News"}[item["type"]]


def english_link(label, url, japanese_source=False):
    # Internal URLs such as technology.html remain relative to the English page.
    return link(label, url) + (" (in Japanese)" if url and japanese_source else "")


def render_topic_en(item):
    d = item.get("details", {})
    status = localized(d, "status")
    meta = [f'<time datetime="{escape(item["date"]["start"])}">{escape(format_english_date(item["date"]))}</time>',
            f'<span class="sps-topic-kind">{escape(english_kind(item))}</span>']
    if status:
        meta.append(f'<span class="sps-topic-status">{escape(status)}</span>')
    url = item.get("url")
    if not url and "research-record" in item["archives"]:
        url = "technology.html#research-record"
    heading = english_link(localized(item, "title"), url, item["type"] == "press-release")
    parts = [f'<div class="sps-topic-meta">{"".join(meta)}</div>', "<div>", heading]
    presentations = localized(d, "presentations", default=[])
    if presentations:
        parts.append('<ul class="sps-topic-presentations">' + "".join(f"<li>{escape(p)}</li>" for p in presentations) + "</ul>")
    elif localized(item, "summary"):
        parts.append(f'<p>{escape(localized(item, "summary"))}</p>')
    parts.append("</div>")
    return '<li data-reveal="">' + "".join(parts) + "</li>"


def render_topics_en(items):
    topics = sorted((i for i in items if i["showInTopics"]), key=sort_key, reverse=True)[:TOPIC_LIMIT]
    return "\n".join(render_topic_en(i) for i in topics)


def render_publication_en(item):
    d = item.get("details", {})
    year = item["date"]["start"][:4]
    index = f"{english_kind(item)} · {year}"
    authors = ", ".join(localized(d, "authors", default=[]))
    venue = localized(d, "venue")
    if d.get("pages"):
        venue += f", pp. {d['pages']}"
    parts = ['<article class="sps-record" data-reveal="">',
             f'<span class="sps-card-index">{escape(index)}</span>',
             f'<h4>{escape(localized(item, "title"))}</h4>']
    citation = " · ".join(filter(None, (authors, venue)))
    if citation:
        parts.append(f"<p>{escape(citation)}</p>")
    status = localized(d, "status")
    if status or item.get("url"):
        info = []
        if status:
            info.append(f'{escape(status)} ({escape(format_english_date(item["date"]))})')
        if item.get("url"):
            info.append(link("DOI" if "doi.org/" in item["url"] else "Publication", item["url"]))
        parts.append("<p>" + " · ".join(info) + "</p>")
    summary = localized(item, "summary")
    if summary:
        parts.append(f"<p>{escape(summary)}</p>")
    return "\n".join(parts + ["</article>"])


def render_conference_en(item):
    title = escape(localized(item, "title"))
    when = escape(format_english_date(item["date"]))
    presentations = localized(item.get("details", {}), "presentations", default=[])
    return f"<li><strong>{title}, {when}</strong>" + "".join(f"<span>{escape(p)}</span>" for p in presentations) + "</li>"


def render_patent_en(item):
    d = item.get("details", {})
    links = d.get("links", [])
    rows = []
    for key, label in (("inventors", "Inventors"), ("rightsHolders", "Rights holders")):
        values = localized(d, key, default=[])
        if values:
            rows.append(fact(label, escape(", ".join(values))))
    # Match links using the original Japanese label, not the translated label.
    for key, date_key, label, prefix, date_label in (
        ("applicationNumber", "applicationDate", "Japanese application number", None, "Filed"),
        ("patentNumber", "registrationDate", "Granted patent number", "登録特許情報", "Registered"),
        ("publicationNumber", "publicationDate", "Published patent application", "公開特許情報", "Published"),
        ("pctApplicationNumber", "pctApplicationDate", "PCT international application", None, "Filed"),
    ):
        number = localized(d, key)
        if not number:
            continue
        entry = next((e for e in links if prefix and e.get("label", "").startswith(prefix)), None)
        value = link(number, entry["url"] if entry else None)
        if d.get(date_key):
            when = format_english_date({"start": d[date_key], "precision": "day"})
            value += f" ({date_label}: {escape(when)})"
        rows.append(fact(label, value))
    applicants = localized(d, "pctApplicants", default=[])
    if applicants:
        rows.append(fact("PCT applicants", escape(", ".join(applicants))))
    announcement = next((e for e in links if e.get("label") == "国内出願に関する公表情報"), None)
    if announcement:
        rows.append(fact("Public announcement", "The transfer of the right to obtain a patent and the filing of the application were announced by " + english_link("Space Seed Holdings", announcement["url"], True) + "."))
    status = localized(d, "status")
    if status:
        rows.append(fact("Status", escape(status)))
    note = localized(d, "note")
    note_html = f'<p class="sps-note">{escape(note)}</p>' if note else ""
    return ('<article class="sps-record" data-reveal="">'
            f'<h4>{escape(localized(item, "title"))}</h4>'
            f'<dl class="sps-fact-list">{"".join(rows)}</dl>{note_html}</article>')


def render_research_records_en(items):
    archived = [i for i in items if "research-record" in i["archives"]]
    groups = []
    for kind, heading, renderer in (
        ("publication", "Journal Articles, Commentaries and Books", render_publication_en),
        ("conference", "Conference Presentations", render_conference_en),
        ("patent", "Patent Applications and Patent Information", render_patent_en),
    ):
        records = sorted((i for i in archived if i["type"] == kind), key=sort_key, reverse=True)
        if not records:
            continue
        body = "".join(renderer(i) for i in records)
        if kind == "conference":
            body = '<ul class="sps-publication-list" data-reveal="">' + body + "</ul>"
        groups.append(f'<div class="sps-record-group"><h3 class="sps-record-heading">{heading}</h3>{body}</div>')
    return "\n".join(groups)


def render_press_release_en(item):
    summary = localized(item, "summary")
    summary_markup = f"<p>{escape(summary)}</p>" if summary else ""
    return (f'<li data-reveal=""><time datetime="{escape(item["date"]["start"])}">'
            f'{escape(format_english_date(item["date"]))}</time><div>'
            f'{english_link(localized(item, "title"), item.get("url"), True)}{summary_markup}</div></li>')


def render_press_releases_en(items):
    records = sorted((i for i in items if i["type"] == "press-release" and "press-releases" in i["archives"]), key=sort_key, reverse=True)
    return "\n".join(render_press_release_en(i) for i in records)


def render_milestone_en(item):
    d = item.get("details", {})
    if item["type"] == "news":
        year = item["date"]["start"][:4]
        project = localized(d, "researchTheme")
        project_text = link(f"Research project: {project}", d.get("projectImageUrl"))
        title = english_link(localized(item, "title"), item.get("url"), True)
        program = escape(localized(d, "program"))
        period = escape(localized(d, "period"))
        funding = escape(localized(d, "funding"))
        return ('<article class="sps-progress-card" data-reveal="">'
                f'<span class="sps-card-index">Selected in FY {escape(year)}</span>'
                f'<h3>{program}<br />{title}</h3>'
                f'<p class="sps-project-title">{project_text}</p>'
                f'<p>Research period: {period}. Funding: {funding}.</p></article>')
    applied = date.fromisoformat(d["applicationDate"])
    pct = date.fromisoformat(d["pctApplicationDate"])
    note = localized(d, "note")
    note_html = f'<p class="sps-note">{escape(note)}</p>' if note else ""
    return ('<article class="sps-progress-card" data-reveal="">'
            f'<span class="sps-card-index">{applied.year}–{pct.year} / IP</span>'
            '<h3>From a Japanese patent application to a PCT international application</h3>'
            f'<p>A Japanese patent application ({escape(localized(d, "applicationNumber"))}) was filed in {applied.year}, '
            f'followed by a PCT international application ({escape(d["pctApplicationNumber"])}) in {pct.year}.</p>'
            f'{note_html}</article>')


def render_milestones_en(items):
    records = sorted((i for i in items if i.get("showInMilestones")), key=sort_key, reverse=True)
    return "\n".join(render_milestone_en(i) for i in records)


def update_english_pages(items):
    directory = ROOT / "uhp-sps" / "en"
    pages = {
        "index.html": [("TOPICS", render_topics_en), ("MILESTONES", render_milestones_en)],
        "technology.html": [("RESEARCH-RECORDS", render_research_records_en), ("PRESS-RELEASES", render_press_releases_en)],
    }
    # Prepare all existing pages before writing; malformed markers fail explicitly.
    pending = []
    for filename, blocks in pages.items():
        path = directory / filename
        if not path.exists():
            print(f"Skipped English page (not created yet): {path.relative_to(ROOT)}")
            continue
        document = path.read_text(encoding="utf-8")
        for name, renderer in blocks:
            document = replace_generated_block(document, name, renderer(items))
        pending.append((path, document))
    for path, document in pending:
        path.write_text(document, encoding="utf-8")
        print(f"Updated English page: {path.relative_to(ROOT)}")


'''


def upgrade(path):
    original = path.read_text(encoding="utf-8")
    if "def update_english_pages(" in original:
        print("English support already installed; no changes made.")
        return
    anchor = "def main():\n"
    call_anchor = '    print(f"Generated research sections from {len(items)} records.")'
    if original.count(anchor) != 1 or original.count(call_anchor) != 1:
        raise SystemExit("Unexpected script version; no changes made. Please check the current source.")
    updated = original.replace(anchor, ENGLISH + anchor, 1).replace(call_anchor, "    update_english_pages(items)\n" + call_anchor, 1)
    compile(updated, str(path), "exec")
    backup = path.with_suffix(".py.bak")
    if backup.exists():
        raise SystemExit(f"Backup already exists: {backup}; no changes made.")
    backup.write_text(original, encoding="utf-8")
    path.write_text(updated, encoding="utf-8")
    print(f"Updated: {path}\nBackup: {backup}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=Path("scripts/build_research_pages.py"))
    upgrade(parser.parse_args().path)
