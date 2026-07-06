# -*- coding: utf-8 -*-
"""
knowledge_updater.py - Self-improving crawl pipeline for Skill #149
(Viral Short-form Video Script Builder, cluster: marketing-content-branding).

Pipeline:
  1. Crawl ArXiv (cs.SI, cs.HC) recent listings + authoritative web sources.
  2. Parse entries -> title, authors, year, venue, url, abstract.
  3. Score -> rank by recency + domain-keyword relevance.
  4. Deduplicate -> skip entries whose URL/DOI hash already exists in the brain.
  5. Append -> add scored, deduped entries to SECOND-KNOWLEDGE-BRAIN.md
     under a dated "### Auto-crawl YYYY-MM-DD" section.

Graceful degradation: if crawl4ai / network is unavailable, log and exit 0
so the skill keeps working off the existing knowledge base.

Usage:
  python tools/knowledge_updater.py                 # live crawl + append
  python tools/knowledge_updater.py --dry-run        # parse + score + print, no write
  python tools/knowledge_updater.py --limit 5        # cap appended entries
  python tools/knowledge_updater.py --brain PATH     # override brain file
  python tools/knowledge_updater.py --verbose        # debug logging

Schedule: weekly cron recommended.

Exit codes:
  0  success (incl. degraded "0 new entries" runs)
  2  brain file missing/unreadable
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import logging
import os
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from typing import Iterable

DEFAULT_BRAIN = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "SECOND-KNOWLEDGE-BRAIN.md"
)

ARXIV_CATEGORIES = ["cs.SI", "cs.HC"]
WEB_SOURCES = [
    "https://www.tiktok.com/creators",
    "https://www.youtube.com/creators",
    "https://sproutsocial.com/insights",
    "https://blog.hootsuite.com",
]
SEARCH_QUERIES = [
    "short-form video retention hook psychology",
    "tiktok reels viral format trends",
    "attention economy behavioral triggers video",
    "watch-time optimization short video",
]
# Relevance keywords deduped and lowercased for scoring.
RELEVANCE_KEYWORDS = sorted({w.lower() for q in SEARCH_QUERIES for w in q.split()})

HASH_RE = re.compile(r"<!--hash:([0-9a-f]{16})-->")
ARXIV_ID_RE = re.compile(r"arXiv:(\d{4}\.\d{4,5}(?:v\d+)?)")
ARXIV_ABS_URL = "https://arxiv.org/abs/{aid}"
ARXIV_API_URL = (
    "http://export.arxiv.org/api/query"
    "?search_query=cat:{cat}&start=0&max_results={max_results}"
    "&sortBy=submittedDate&sortOrder=descending"
)
# Atom + OpenSearch + arXiv extension namespaces.
NS = {
    "atom": "http://www.w3.org/2005/Atom",
    "arxiv": "http://arxiv.org/schemas/atom",
    "opensearch": "http://a9.com/-/spec/opensearch/1.1/",
}

log = logging.getLogger("knowledge_updater")


# --------------------------------------------------------------------------- #
# Data model
# --------------------------------------------------------------------------- #
@dataclass
class Entry:
    title: str
    authors: str
    year: str
    venue: str
    url: str
    abstract: str = ""
    # populated after scoring
    relevance: float = 0.0
    hash: str = ""

    def to_markdown(self, date_iso: str) -> str:
        return (
            f"- {date_iso} - **{self.title}** ({self.venue}, {self.year}) "
            f"[{self.url}] relevance={self.relevance:.2f} "
            f"authors={self.authors or '-'} <!--hash:{self.hash}-->"
        )


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def url_hash(url: str) -> str:
    """16-hex-char sha256 prefix used for dedup, embedded as an HTML comment."""
    return hashlib.sha256((url or "").strip().lower().encode("utf-8")).hexdigest()[:16]


def existing_hashes(text: str) -> set[str]:
    return set(HASH_RE.findall(text))


def relevance_score(title: str, abstract: str) -> float:
    """Fraction of distinct relevance keywords present in title+abstract (0..1)."""
    blob = f"{title} {abstract}".lower()
    if not RELEVANCE_KEYWORDS:
        return 0.0
    hits = sum(1 for kw in RELEVANCE_KEYWORDS if kw in blob)
    return hits / len(RELEVANCE_KEYWORDS)


def parse_arxiv(markdown: str) -> list[Entry]:
    """Extract arXiv entries from a crawl4ai listing page's markdown.

    Titles are not reliably present in raw listing markdown, so abstracts stay
    empty here; relevance scoring then relies on the title field. Prefer
    parse_arxiv_atom (the Atom API path) for richer metadata.
    """
    out: list[Entry] = []
    seen_ids: set[str] = set()
    for m in ARXIV_ID_RE.finditer(markdown):
        aid = m.group(1)
        base = aid.split("v")[0]
        if base in seen_ids:
            continue
        seen_ids.add(base)
        out.append(
            Entry(
                title=f"ArXiv {base}",
                authors="-",
                year=str(datetime.date.today().year),
                venue="arXiv",
                url=ARXIV_ABS_URL.format(aid=base),
                abstract="",
            )
        )
    return out


def parse_arxiv_atom(xml: str) -> list[Entry]:
    """Parse an arXiv Atom API response into Entry objects with full metadata.

    Robust to missing fields; skips feed-level metadata (the first <entry> tag
    that is actually the query description is filtered by checking for a
    <summary> or an arxiv:primary_subject, since the arXiv API does not emit a
    feed-level <entry>; we instead simply parse every <entry>).
    """
    entries: list[Entry] = []
    try:
        root = ET.fromstring(xml)
    except ET.ParseError as exc:
        log.warning("arxiv atom parse failed: %s", exc)
        return entries
    for el in root.findall("atom:entry", NS):
        id_el = el.find("atom:id", NS)
        title_el = el.find("atom:title", NS)
        summary_el = el.find("atom:summary", NS)
        published_el = el.find("atom:published", NS)
        author_names = [a.find("atom:name", NS) for a in el.findall("atom:author", NS)]
        authors = "; ".join(n.text.strip() for n in author_names if n is not None and n.text)
        if id_el is None or not id_el.text:
            continue
        raw_id = id_el.text.strip()
        # raw_id like http://arxiv.org/abs/2607.02163v1
        aid = raw_id.rstrip("/").rsplit("/", 1)[-1].split("v")[0]
        if not re.fullmatch(r"\d{4}\.\d{4,5}", aid):
            continue
        title = " ".join((title_el.text or "").split()) if title_el is not None else f"ArXiv {aid}"
        abstract = " ".join((summary_el.text or "").split()) if summary_el is not None else ""
        year = (published_el.text[:4] if published_el is not None and published_el.text else
                str(datetime.date.today().year))
        entries.append(
            Entry(
                title=title or f"ArXiv {aid}",
                authors=authors or "-",
                year=year,
                venue="arXiv",
                url=ARXIV_ABS_URL.format(aid=aid),
                abstract=abstract,
            )
        )
    return entries


# --------------------------------------------------------------------------- #
# Fetch (with graceful degradation)
# --------------------------------------------------------------------------- #
def fetch_arxiv_with_crawl4ai(crawler) -> list[Entry]:
    entries: list[Entry] = []
    for cat in ARXIV_CATEGORIES:
        url = f"https://arxiv.org/list/{cat}/recent"
        try:
            res = crawler.run(url=url)
            md = getattr(res, "markdown", "") or ""
            entries.extend(parse_arxiv(md))
            log.info("arxiv %s: %d entries", cat, len(entries))
        except Exception as exc:  # noqa: BLE001 - external lib failures are expected
            log.warning("arxiv %s failed: %s", cat, exc)
    return entries


def fetch_web_with_crawl4ai(crawler) -> list[Entry]:
    entries: list[Entry] = []
    year = str(datetime.date.today().year)
    for src in WEB_SOURCES:
        try:
            res = crawler.run(url=src)
            md = getattr(res, "markdown", "") or ""
            if not md.strip():
                continue
            entries.append(
                Entry(
                    title=f"Update scan: {src}",
                    authors="-",
                    year=year,
                    venue=src,
                    url=src,
                    abstract=md[:600],
                )
            )
        except Exception as exc:  # noqa: BLE001
            log.warning("source %s failed: %s", src, exc)
    return entries


def fetch_with_httpx(max_results_per_category: int = 25) -> list[Entry]:
    """Lightweight fallback when crawl4ai is not installed.

    Uses the arXiv Atom API (returns structured title+abstract+authors+year),
    which makes relevance scoring meaningful. No web-source fetching here
    (those return HTML that needs rendering); web sources are crawl4ai-only.
    """
    entries: list[Entry] = []
    try:
        import httpx  # type: ignore
    except Exception as exc:  # noqa: BLE001
        log.info("httpx unavailable (%s); skipping httpx fallback.", exc)
        return entries
    for cat in ARXIV_CATEGORIES:
        url = ARXIV_API_URL.format(cat=cat, max_results=max_results_per_category)
        try:
            with httpx.Client(timeout=30.0, follow_redirects=True) as client:
                r = client.get(url, headers={"User-Agent": "knowledge_updater/1.0 (skill #149)"})
                r.raise_for_status()
                parsed = parse_arxiv_atom(r.text)
                entries.extend(parsed)
                log.info("arxiv api %s: %d entries", cat, len(parsed))
        except Exception as exc:  # noqa: BLE001
            log.warning("httpx arxiv %s failed: %s", cat, exc)
    return entries


def fetch_entries() -> list[Entry]:
    """Return candidate entries. Uses crawl4ai when available, else httpx, else []."""
    try:
        from crawl4ai import WebCrawler  # type: ignore
    except Exception as exc:  # noqa: BLE001
        log.info("crawl4ai unavailable (%s); trying httpx fallback.", exc)
        return fetch_with_httpx()

    entries: list[Entry] = []
    try:
        crawler = WebCrawler()
        crawler.warmup()
        entries.extend(fetch_arxiv_with_crawl4ai(crawler))
        entries.extend(fetch_web_with_crawl4ai(crawler))
    except Exception as exc:  # noqa: BLE001
        log.warning("crawl4ai run failed (%s); trying httpx fallback.", exc)
        entries.extend(fetch_with_httpx())
    return entries


# --------------------------------------------------------------------------- #
# Score + dedup + append
# --------------------------------------------------------------------------- #
def score_and_dedup(
    entries: Iterable[Entry], seen: set[str], limit: int | None = None
) -> list[Entry]:
    """Score, dedup against existing hashes, drop zero-relevance, sort by relevance."""
    scored: list[Entry] = []
    for e in entries:
        e.relevance = relevance_score(e.title, e.abstract)
        e.hash = url_hash(e.url)
        if not e.url or e.hash in seen:
            continue
        if e.relevance <= 0.0:
            continue
        scored.append(e)
        seen.add(e.hash)
    scored.sort(key=lambda e: e.relevance, reverse=True)
    if limit is not None and limit > 0:
        scored = scored[:limit]
    return scored


def read_brain(path: str) -> str:
    if not os.path.exists(path):
        log.error("knowledge brain not found: %s", path)
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def append_entries(path: str, scored: list[Entry]) -> int:
    if not scored:
        return 0
    today = datetime.date.today().isoformat()
    block = "\n".join(e.to_markdown(today) for e in scored)
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"\n### Auto-crawl {today}\n{block}\n")
    return len(scored)


# --------------------------------------------------------------------------- #
# CLI
# --------------------------------------------------------------------------- #
def build_arg_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="knowledge_updater.py",
        description="Self-improving crawl pipeline for Skill #149 (viral-video-script-builder).",
    )
    p.add_argument("--dry-run", action="store_true", help="parse + score + print, do not write to the brain.")
    p.add_argument("--limit", type=int, default=0, help="cap appended entries (0 = no cap).")
    p.add_argument("--brain", default=DEFAULT_BRAIN, help="path to SECOND-KNOWLEDGE-BRAIN.md.")
    p.add_argument("--verbose", "-v", action="store_true", help="debug logging.")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_arg_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="[%(levelname)s] %(message)s",
    )
    log.info("knowledge_updater for skill #149 (viral-video-script-builder) starting.")

    text = read_brain(args.brain)
    if not text:
        # Allow --dry-run even if the brain is missing (no write happens).
        if args.dry_run:
            log.warning("brain missing but --dry-run set; continuing without append.")
        else:
            return 2
    seen = existing_hashes(text) if text else set()

    entries = fetch_entries()
    log.info("fetched %d candidate entries.", len(entries))
    limit = args.limit if args.limit > 0 else None
    scored = score_and_dedup(entries, seen, limit=limit)

    if not scored:
        log.info("no new, relevant, non-duplicate entries this run.")
        return 0

    if args.dry_run:
        today = datetime.date.today().isoformat()
        for e in scored:
            print(e.to_markdown(today))
        log.info("dry-run: would append %d entries.", len(scored))
        return 0

    added = append_entries(args.brain, scored)
    log.info("appended %d new entries to %s", added, args.brain)
    return 0


if __name__ == "__main__":
    sys.exit(main())
