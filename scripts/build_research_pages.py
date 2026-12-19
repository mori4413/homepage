#!/usr/bin/env python3
import html
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit
from xml.dom import Node, minidom


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "research-items.json"
TOPIC_LIMIT = 5


# def escape(value):
#     return html.escape(str(value), quote=True)
def escape(value):
    text = html.escape(str(value), quote=True)

    # Allow subscript and superscript tags
    for tag in ("sub", "sup"):
        text = text.replace(f"&lt;{tag}&gt;", f"<{tag}>")
        text = text.replace(f"&lt;/{tag}&gt;", f"</{tag}>")

    return text

def validate_items(data):
    if data.get("schemaVersion") != 1 or not isinstance(data.get("items"), list):
        raise ValueError("Unsupported research-items.json structure")

    ids = set()
    valid_types = {"conference", "press-release", "patent", "publication", "news"}
    valid_archives = {"research-record", "press-releases"}
    for item in data["items"]:
        for key in ("id", "type", "date", "title", "showInTopics", "archives"):
            if key not in item:
                raise ValueError(f"{item.get('id', 'record')}: missing {key}")
        if item["id"] in ids:
            raise ValueError(f"Duplicate record id: {item['id']}")
        ids.add(item["id"])
        if item["type"] not in valid_types:
            raise ValueError(f"{item['id']}: unsupported type {item['type']}")
        if not isinstance(item["showInTopics"], bool):
            raise ValueError(f"{item['id']}: showInTopics must be boolean")
        if not isinstance(item["archives"], list) or not set(item["archives"]) <= valid_archives:
            raise ValueError(f"{item['id']}: invalid archives")
        if "showInMilestones" in item:
            if not isinstance(item["showInMilestones"], bool):
                raise ValueError(f"{item['id']}: showInMilestones must be boolean")
            if item["showInMilestones"] and item["type"] not in {"news", "patent"}:
                raise ValueError(f"{item['id']}: unsupported milestone type {item['type']}")

        record_date = item["date"]
        start = record_date.get("start", "")
        precision = record_date.get("precision")
        if precision == "day":
            date.fromisoformat(start)
            if "end" in record_date:
                if date.fromisoformat(record_date["end"]) < date.fromisoformat(start):
                    raise ValueError(f"{item['id']}: date.end precedes date.start")
        elif precision == "year":
            if not re.fullmatch(r"\d{4}", start):
                raise ValueError(f"{item['id']}: year precision requires YYYY")
        else:
            raise ValueError(f"{item['id']}: date precision must be day or year")

        url = item.get("url")
        if url:
            validate_url(url, item["id"])
        if item["type"] == "publication":
            publication_type = item.get("details", {}).get("publicationType")
            if publication_type not in {"journal-article", "commentary", "book-chapter"}:
                raise ValueError(f"{item['id']}: unsupported publicationType")

    return data["items"]


def validate_url(url, item_id):
    parsed = urlsplit(url)
    if parsed.scheme not in ("", "http", "https") or url.startswith("//"):
        raise ValueError(f"{item_id}: unsupported URL: {url}")


def sort_key(item):
    start = item["date"]["start"]
    if item["date"]["precision"] == "year":
        return int(start), 0, 0
    value = date.fromisoformat(start)
    return value.year, value.month, value.day


def format_topic_date(record_date):
    start_text = record_date["start"]
    if record_date["precision"] == "year":
        return f"{start_text}年"

    start = date.fromisoformat(start_text)
    end_text = record_date.get("end")
    if not end_text:
        return start.strftime("%Y.%m.%d")

    end = date.fromisoformat(end_text)
    if start.year == end.year and start.month == end.month:
        return f"{start:%Y.%m.%d}–{end.day:02d}"
    if start.year == end.year:
        return f"{start:%Y.%m.%d}–{end:%m.%d}"
    return f"{start:%Y.%m.%d}–{end:%Y.%m.%d}"


def format_japanese_date(record_date):
    start_text = record_date["start"]
    if record_date["precision"] == "year":
        return f"{start_text}年"

    start = date.fromisoformat(start_text)
    end_text = record_date.get("end")
    if not end_text:
        return f"{start.year}年{start.month}月{start.day}日"

    end = date.fromisoformat(end_text)
    if start.year == end.year and start.month == end.month:
        return f"{start.year}年{start.month}月{start.day}–{end.day}日"
    if start.year == end.year:
        return f"{start.year}年{start.month}月{start.day}日–{end.month}月{end.day}日"
    return (
        f"{start.year}年{start.month}月{start.day}日–"
        f"{end.year}年{end.month}月{end.day}日"
    )


def link(label, url):
    if not url:
        return escape(label)
    validate_url(url, "generated link")
    attrs = f'href="{escape(url)}"'
    if urlsplit(url).scheme in ("http", "https"):
        attrs += ' target="_blank" rel="noopener noreferrer"'
    return f"<a {attrs}>{escape(label)}</a>"


def topic_kind(item):
    if item["type"] == "publication":
        publication_type = item.get("details", {}).get("publicationType")
        if publication_type == "journal-article":
            return "査読論文"
        if publication_type == "commentary":
            return "解説"
        if publication_type == "book-chapter":
            return "書籍"
    labels = {
        "conference": "学会発表",
        "press-release": "プレスリリース",
        "patent": "特許情報",
        "publication": "研究業績",
        "news": "お知らせ",
    }
    return labels[item["type"]]


def render_topic(item):
    record_date = item["date"]
    details = item.get("details", {})
    status = details.get("status")
    meta = [
        f'<time datetime="{escape(record_date["start"])}">{escape(format_topic_date(record_date))}</time>',
        f'<span class="sps-topic-kind">{escape(topic_kind(item))}</span>',
    ]
    if status:
        meta.append(f'<span class="sps-topic-status">{escape(status)}</span>')

    url = item.get("url")
    if not url and "research-record" in item["archives"]:
        url = "technology.html#research-record"
    heading = link(item["title"], url)
    content = [f'<div class="sps-topic-meta">{"".join(meta)}</div>', "<div>", f"{heading}"]
    presentations = details.get("presentations", [])
    if presentations:
        entries = []
        for presentation in presentations:
            title = escape(presentation)
            if any("\u3040" <= char <= "\u9fff" for char in presentation):
                title = f"「{title}」"
            entries.append(f"<li>{title}</li>")
        content.append(
            '<ul class="sps-topic-presentations">' + "".join(entries) + "</ul>"
        )
    elif item.get("summary"):
        content.append(f"<p>{escape(item['summary'])}</p>")
    content.append("</div>")
    return '<li data-reveal="">' + "".join(content) + "</li>"


def render_topics(items):
    topics = sorted(
        (item for item in items if item["showInTopics"]),
        key=sort_key,
        reverse=True,
    )[:TOPIC_LIMIT]
    return "\n".join(render_topic(item) for item in topics)


def render_publication(item):
    details = item.get("details", {})
    kind = details.get("publicationType")
    year = item["date"]["start"][:4]
    if kind == "journal-article":
        index = "Peer-reviewed · Accepted" if details.get("status") == "掲載決定" else "査読論文"
    elif kind == "commentary":
        index = f"解説 · {year}"
    else:
        index = f"書籍 · {year}"

    authors = "、".join(details.get("authors", []))
    venue = details.get("venue", "")
    pages = details.get("pages")
    if pages:
        venue = f"{venue}, pp.{pages}"

    parts = [
        '<article class="sps-record" data-reveal="">',
        f'<span class="sps-card-index">{escape(index)}</span>',
        f"<h4>{escape(item['title'])}</h4>",
    ]
    if authors or venue:
        citation = escape(authors)
        if authors and venue:
            citation += " · "
        if venue:
            citation += escape(venue)
        parts.append(f"<p>{citation}</p>")

    summary = item.get("summary")
    if kind == "journal-article":
        status = details.get("status")
        doi = link("DOI", item.get("url"))
        statement = (
            f"{escape(status)}（{escape(format_japanese_date(item['date']))}）{doi}"
        )
        if summary:
            statement += f"。{escape(summary)}"
        parts.append(f"<p>{statement}</p>")
    elif summary:
        parts.append(f"<p>{escape(summary)}</p>")
    parts.append("</article>")
    return "\n".join(parts)


def render_conference(item):
    title = escape(item["title"])
    date_label = escape(format_japanese_date(item["date"]))
    presentations = []
    for presentation in item.get("details", {}).get("presentations", []):
        text = escape(presentation)
        if any("\u3040" <= char <= "\u9fff" for char in presentation):
            text = f"「{text}」"
        presentations.append(f"<span>{text}</span>")
    return (
        "<li>"
        f"<strong>{title}、{date_label}</strong>"
        + "".join(presentations)
        + "</li>"
    )


def fact(label, value):
    return f"<div><dt>{escape(label)}</dt><dd>{value}</dd></div>"


def render_patent(item):
    details = item.get("details", {})
    links = details.get("links", [])
    rows = []

    if details.get("inventors"):
        rows.append(fact("発明者", escape("、".join(details["inventors"]))))
    if details.get("rightsHolders"):
        rows.append(fact("権利者・企業名義", escape("、".join(details["rightsHolders"]))))
    if details.get("applicationNumber"):
        applied = format_japanese_date(
            {"start": details["applicationDate"], "precision": "day"}
        )
        rows.append(fact("出願番号", f"{escape(details['applicationNumber'])}（{escape(applied)}）"))
    if details.get("patentNumber"):
        registered = format_japanese_date(
            {"start": details["registrationDate"], "precision": "day"}
        )
        registered_link = next(
            (entry for entry in links if entry["label"].startswith("登録特許情報")),
            None,
        )
        href = registered_link["url"] if registered_link else None
        patent_number = link(details["patentNumber"], href)
        rows.append(fact("特許番号", f"{patent_number}（登録日・発行日：{escape(registered)}）"))
    if details.get("publicationNumber"):
        published = format_japanese_date(
            {"start": details["publicationDate"], "precision": "day"}
        )
        published_link = next(
            (entry for entry in links if entry["label"].startswith("公開特許情報")),
            None,
        )
        href = published_link["url"] if published_link else None
        publication_number = link(details["publicationNumber"], href)
        rows.append(fact("公開特許公報", f"{publication_number}（公開日：{escape(published)}）"))
    if details.get("pctApplicationNumber"):
        pct_date = format_japanese_date(
            {"start": details["pctApplicationDate"], "precision": "day"}
        )
        value = f"{escape(details['pctApplicationNumber'])}（{escape(pct_date)}）"
        rows.append(fact("PCT国際出願", value))
    if details.get("pctApplicants"):
        rows.append(fact("PCT出願名義", escape("、".join(details["pctApplicants"]))))
    if details.get("applicationNumber") and details.get("pctApplicationNumber"):
        announcement = next(
            (entry for entry in links if entry["label"] == "国内出願に関する公表情報"),
            None,
        )
        announcement_link = (
            link("スペースシードホールディングスの発表", announcement["url"])
            if announcement
            else ""
        )
        rows.append(
            fact(
                "国内出願に関する公表情報",
                f"特許を受ける権利の譲渡および出願について、{announcement_link}で公表されています。",
            )
        )

    note = (
        f'<p class="sps-note">{escape(details["note"])}</p>'
        if details.get("note")
        else ""
    )
    return (
        '<article class="sps-record" data-reveal="">'
        f"<h4>「{escape(item['title'])}」</h4>"
        f'<dl class="sps-fact-list">{"".join(rows)}</dl>'
        f"{note}</article>"
    )


def render_research_records(items):
    archived = [item for item in items if "research-record" in item["archives"]]
    publications = sorted(
        (item for item in archived if item["type"] == "publication"),
        key=sort_key,
        reverse=True,
    )
    conferences = sorted(
        (item for item in archived if item["type"] == "conference"),
        key=sort_key,
        reverse=True,
    )
    patents = sorted(
        (item for item in archived if item["type"] == "patent"),
        key=sort_key,
        reverse=True,
    )

    groups = []
    if publications:
        groups.append(
            '<div class="sps-record-group">'
            '<h3 class="sps-record-heading">論文・解説・著書</h3>'
            + "".join(render_publication(item) for item in publications)
            + "</div>"
        )
    if conferences:
        groups.append(
            '<div class="sps-record-group">'
            '<h3 class="sps-record-heading">学会発表・国際会議</h3>'
            '<ul class="sps-publication-list" data-reveal="">'
            + "".join(render_conference(item) for item in conferences)
            + "</ul></div>"
        )
    if patents:
        groups.append(
            '<div class="sps-record-group">'
            '<h3 class="sps-record-heading">特許出願・特許情報</h3>'
            + "".join(render_patent(item) for item in patents)
            + "</div>"
        )
    return "\n".join(groups)


def render_press_release(item):
    start = item["date"]["start"]
    summary = item.get("summary")
    summary_markup = f"<p>{escape(summary)}</p>" if summary else ""
    return (
        '<li data-reveal="">'
        f'<time datetime="{escape(start)}">{escape(format_topic_date(item["date"]))}</time>'
        "<div>"
        f'{link(item["title"], item.get("url"))}'
        f"{summary_markup}"
        "</div></li>"
    )


def render_press_releases(items):
    releases = sorted(
        (
            item
            for item in items
            if item["type"] == "press-release"
            and "press-releases" in item["archives"]
        ),
        key=sort_key,
        reverse=True,
    )
    return "\n".join(render_press_release(item) for item in releases)


def render_milestone(item):
    details = item.get("details", {})
    if item["type"] == "news":
        period_label = f"{item['date']['start'][:4]}年度 採択"
        project = details.get("researchTheme", "")
        image_url = details.get("projectImageUrl")
        project_text = link(f"研究課題：{project}", image_url) if image_url else escape(project)
        description = (
            f"{escape(item['date']['start'][:4])}年度に採択。研究期間は"
            f"{escape(details.get('period', ''))}、支援額は{escape(details.get('funding', ''))}です。"
        )
        program = escape(details.get("program", ""))
        title_link = link(item["title"], item.get("url"))
        return (
            '<article class="sps-progress-card" data-reveal="">'
            f'<span class="sps-card-index">{escape(period_label)}</span>'
            f"<h3>{program}<br />「{title_link}」</h3>"
            f'<p class="sps-project-title">{project_text}</p>'
            f"<p>{description}</p></article>"
        )

    pct_date = date.fromisoformat(details["pctApplicationDate"])
    application_date = date.fromisoformat(details["applicationDate"])
    note = (
        f'<p class="sps-note">{escape(details["note"])}</p>'
        if details.get("note")
        else ""
    )
    return (
        '<article class="sps-progress-card" data-reveal="">'
        '<span class="sps-card-index">2025–2026 / IP</span>'
        "<h3>国内出願からPCT国際出願へ</h3>"
        "<p>装置技術に関する国内出願（"
        f"{escape(details['applicationNumber'])}、{application_date.year}年"
        "）に続き、"
        f"{pct_date.year}年にPCT国際出願（{escape(details['pctApplicationNumber'])}）を行いました。</p>"
        f"{note}</article>"
    )


def render_milestones(items):
    milestones = sorted(
        (item for item in items if item.get("showInMilestones")),
        key=sort_key,
        reverse=True,
    )
    return "\n".join(render_milestone(item) for item in milestones)


def replace_generated_block(document, name, content):
    start = f"<!-- GENERATED:{name}:START -->"
    end = f"<!-- GENERATED:{name}:END -->"
    if document.count(start) != 1 or document.count(end) != 1:
        raise ValueError(f"Expected exactly one generated block for {name}")
    start_index = document.index(start) + len(start)
    end_index = document.index(end)
    if end_index < start_index:
        raise ValueError(f"Generated block markers are out of order for {name}")
    fragment = minidom.parseString(f"<fragment>{content}</fragment>").documentElement
    remove_whitespace_nodes(fragment)
    formatted = "\n".join(
        child.toprettyxml(indent="  ").strip()
        for child in fragment.childNodes
        if child.nodeType != Node.TEXT_NODE or child.data.strip()
    )
    marker_start = document.rfind(start, 0, start_index)
    line_start = document.rfind("\n", 0, marker_start) + 1
    start_indent = document[line_start:marker_start]
    end_line_start = document.rfind("\n", 0, end_index) + 1
    end_indent = document[end_line_start:end_index]
    indented = "\n".join(
        f"{start_indent}{line}" if line else line
        for line in formatted.splitlines()
    )
    return (
        document[:start_index]
        + "\n"
        + indented
        + "\n"
        + end_indent
        + document[end_index:]
    )


def remove_whitespace_nodes(node):
    for child in list(node.childNodes):
        if child.nodeType == Node.TEXT_NODE and not child.data.strip():
            node.removeChild(child)
            child.unlink()
        else:
            remove_whitespace_nodes(child)


def update_file(path, blocks):
    document = path.read_text(encoding="utf-8")
    for name, content in blocks:
        document = replace_generated_block(document, name, content)
    path.write_text(document, encoding="utf-8")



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


def main():
    data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    items = validate_items(data)
    update_file(
        ROOT / "uhp-sps" / "index.html",
        [
            ("TOPICS", render_topics(items)),
            ("MILESTONES", render_milestones(items)),
        ],
    )
    update_file(
        ROOT / "uhp-sps" / "technology.html",
        [
            ("RESEARCH-RECORDS", render_research_records(items)),
            ("PRESS-RELEASES", render_press_releases(items)),
        ],
    )
    update_english_pages(items)
    print(f"Generated research sections from {len(items)} records.")


if __name__ == "__main__":
    main()
