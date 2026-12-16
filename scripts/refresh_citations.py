"""Refresh the linked counts from one public Google Scholar author page."""
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import parse_qs, urlsplit
from urllib.request import urlopen

AUTHOR = "h5tRzV4AAAAJ"
PROFILE = "https://scholar.google.com/citations?user=" + AUTHOR
# Pin the primary Scholar record for each paper. Never add counts across versions.
PAPERS = {
    "Emotional manipulation by AI companions": ("eQOLeE2rZwMC", "Emotional Manipulation by AI Companions"),
    "AI companions reduce loneliness": ("Tyk-4Ss8FVUC", "AI companions reduce loneliness"),
    "Chatbots and mental health": ("UeHWp8X0CEIC", "Chatbots and Mental Health: Insights into the Safety of Generative AI"),
    "Mourning the loss of AI companions": ("MXK_kJrjxJIC", "Mourning the loss of AI companions"),
    "Self-orienting in human and machine learning": ("2osOgNQ5qMEC", "Self-orienting in human and machine learning"),
}


class Scholar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.records = {}
        self.row = None
        self.field = None

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        classes = attr.get("class", "").split()
        if tag == "tr" and "gsc_a_tr" in classes:
            self.row = {"title": "", "count": ""}
        elif tag == "a" and self.row is not None:
            if "gsc_a_at" in classes:
                query = parse_qs(urlsplit(attr.get("href", "")).query)
                self.row["key"] = query.get("citation_for_view", [""])[0]
                self.field = "title"
            elif "gsc_a_ac" in classes:
                self.field = "count"

    def handle_data(self, data):
        if self.field and self.row is not None:
            self.row[self.field] += data

    def handle_endtag(self, tag):
        if tag == "a":
            self.field = None
        if tag == "tr" and self.row is not None:
            key = self.row.get("key")
            if key in self.records:
                raise ValueError("Ambiguous Scholar record")
            self.records[key] = self.row
            self.row = None
            self.field = None


def decode_page(data, charset=None):
    declared = re.search(rb'charset=["\x27 ]*([a-zA-Z0-9_-]+)', data[:2048], re.I)
    return data.decode(charset or (declared[1].decode("ascii") if declared else "utf-8"))


def update(readme, source, day):
    parser = Scholar()
    parser.feed(source)
    parser.close()
    if not parser.records:
        raise ValueError("Scholar returned no publication rows. Keeping the previous snapshot.")
    counts = {}
    for heading, (key, title) in PAPERS.items():
        record = parser.records.get(f"{AUTHOR}:{key}", {})
        count = record.get("count", "").strip()
        if record.get("title", "").strip().casefold() != title.casefold() or not re.fullmatch(r"[0-9]+", count):
            issue = "missing ID" if not record else "unexpected title or count"
            raise ValueError(f"{heading}: {issue} among {len(parser.records)} Scholar rows. Keeping the previous snapshot.")
        link = f"{PROFILE}&amp;view_op=view_citation&amp;citation_for_view={AUTHOR}:{key}"
        label = "citation" if count == "1" else "citations"
        line = f'### {heading} <sup><a href="{link}">{int(count):,} {label}</a></sup>'
        pattern = r"^### " + re.escape(heading) + r"(?: <sup><a [^\n]*</a></sup>)?$"
        readme, n = re.subn(pattern, lambda _: line, readme, flags=re.M)
        if n != 1:
            raise ValueError(f"Expected exactly one heading for {heading}")
        counts[heading] = int(count)
    marker = "## Selected research"
    stamp = f"*Citation counts from [Google Scholar]({PROFILE}) · {day.day} {day:%B %Y}*"
    pattern = r"^## Selected research$(?:\n\n\*Citation counts from \[Google Scholar\][^\n]*\*)?"
    result, n = re.subn(pattern, lambda _: marker + "\n\n" + stamp, readme, flags=re.M)
    if n != 1:
        raise ValueError("Expected one research section")
    # Sort complete project blocks only. Ties retain their order, and unlisted
    # studies follow papers with a verified count (including zero).
    start = result.index(marker) + len(marker)
    end = re.search(r"^## ", result[start:], flags=re.M)
    stop = start + end.start() if end else len(result)
    intro, *papers = re.split(r"(?=^### )", result[start:stop].rstrip(), flags=re.M)
    if not papers:
        raise ValueError("No papers in the research section")
    def citations(block):
        heading = block.splitlines()[0].removeprefix("### ").split(" <sup>", 1)[0]
        return counts.get(heading, -1)

    papers.sort(key=citations, reverse=True)
    suffix = "\n\n" + result[stop:] if end else "\n"
    return result[:start] + intro + "\n\n".join(p.rstrip() for p in papers) + suffix


if __name__ == "__main__":
    path = Path("README.md")
    original = path.read_text(encoding="utf-8")
    with urlopen(PROFILE + "&hl=en", timeout=25) as response:
        if urlsplit(response.geturl()).hostname != "scholar.google.com":
            raise ValueError("Unexpected response from Scholar")
        source = decode_page(response.read(), response.headers.get_content_charset())
    result = update(original, source, datetime.now(timezone.utc).date())
    print(f"Verified all {len(PAPERS)} linked papers on Google Scholar.")
    if result != original:
        path.write_text(result, encoding="utf-8")
