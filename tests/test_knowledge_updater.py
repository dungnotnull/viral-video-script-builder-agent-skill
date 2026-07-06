# -*- coding: utf-8 -*-
"""
Pytest suite for tools/knowledge_updater.py.

Run with:
    python -m pytest tests/test_knowledge_updater.py -q

All tests are offline: they exercise parsing, scoring, dedup, and append
logic against in-memory/temporary data so no network access is required.
"""
from __future__ import annotations

import os
import sys
import textwrap

import pytest

TOOLS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "tools"))
sys.path.insert(0, TOOLS_DIR)

import knowledge_updater as ku  # noqa: E402


# --------------------------------------------------------------------------- #
# url_hash
# --------------------------------------------------------------------------- #
class TestUrlHash:
    def test_is_16_hex(self):
        h = ku.url_hash("https://arxiv.org/abs/1234.5678")
        assert len(h) == 16
        int(h, 16)  # must be valid hex

    def test_stable(self):
        assert ku.url_hash("https://example.com") == ku.url_hash("https://example.com")

    def test_case_and_whitespace_insensitive(self):
        assert ku.url_hash("https://Example.com/Path ") == ku.url_hash("https://example.com/Path")

    def test_distinct(self):
        assert ku.url_hash("https://a.com") != ku.url_hash("https://b.com")

    def test_empty(self):
        # empty url still yields a deterministic hash, but callers guard on empty url
        assert ku.url_hash("") == ku.url_hash("")


# --------------------------------------------------------------------------- #
# relevance_score
# --------------------------------------------------------------------------- #
class TestRelevanceScore:
    def test_zero_when_no_keywords(self):
        assert ku.relevance_score("hello world", "nothing relevant") == 0.0

    def test_increases_with_more_keywords(self):
        base = ku.relevance_score("video", "")
        more = ku.relevance_score("short-form video retention hook", "")
        assert more > base >= 0.0

    def test_in_range_0_1(self):
        s = ku.relevance_score("tiktok reels viral format trends attention", "video")
        assert 0.0 <= s <= 1.0

    def test_case_insensitive(self):
        assert ku.relevance_score("TIKTOK", "") == ku.relevance_score("tiktok", "")


# --------------------------------------------------------------------------- #
# parse_arxiv
# --------------------------------------------------------------------------- #
class TestParseArxiv:
    def test_extracts_ids(self):
        md = "see arXiv:2301.00001 and arXiv:2405.12345v2 also arXiv:2301.00001 dup"
        out = ku.parse_arxiv(md)
        ids = [e.title.replace("ArXiv ", "") for e in out]
        assert "2301.00001" in ids
        assert "2405.12345" in ids  # version stripped
        assert len(out) == 2  # duplicate id removed

    def test_empty(self):
        assert ku.parse_arxiv("no ids here") == []

    def test_entry_fields(self):
        out = ku.parse_arxiv("arXiv:2405.12345")
        assert len(out) == 1
        e = out[0]
        assert e.url == "https://arxiv.org/abs/2405.12345"
        assert e.venue == "arXiv"
        assert e.hash == ""  # hash assigned later in score_and_dedup


# --------------------------------------------------------------------------- #
# existing_hashes
# --------------------------------------------------------------------------- #
class TestExistingHashes:
    def test_finds_hash_comments(self):
        text = "some line <!--hash:336a36c5a9f4ee25--> and <!--hash:0000000000000000-->"
        h = ku.existing_hashes(text)
        assert "336a36c5a9f4ee25" in h
        assert "0000000000000000" in h
        assert len(h) == 2

    def test_none(self):
        assert ku.existing_hashes("no hashes here") == set()


# --------------------------------------------------------------------------- #
# score_and_dedup
# --------------------------------------------------------------------------- #
class TestScoreAndDedup:
    def _entry(self, url, title="short-form video retention hook", abstract=""):
        return ku.Entry(title=title, authors="-", year="2026", venue="x", url=url, abstract=abstract)

    def test_drops_zero_relevance(self):
        e = self._entry("https://a.com", title="nothing relevant here")
        assert ku.score_and_dedup([e], set()) == []

    def test_drops_empty_url(self):
        e = self._entry("", title="short-form video retention hook")
        assert ku.score_and_dedup([e], set()) == []

    def test_dedups_against_seen(self):
        e = self._entry("https://a.com")
        h = ku.url_hash("https://a.com")
        out = ku.score_and_dedup([e], {h})
        assert out == []

    def test_assigns_hash_and_relevance(self):
        e = self._entry("https://a.com", title="tiktok reels viral video")
        out = ku.score_and_dedup([e], set())
        assert len(out) == 1
        assert out[0].hash == ku.url_hash("https://a.com")
        assert out[0].relevance > 0.0

    def test_sorts_by_relevance_desc(self):
        low = self._entry("https://low.com", title="video")
        high = self._entry("https://high.com", title="tiktok reels viral format trends attention retention hook psychology")
        out = ku.score_and_dedup([low, high], set())
        assert out[0].url == "https://high.com"
        assert out[1].url == "https://low.com"

    def test_limit_caps(self):
        es = [self._entry(f"https://e{i}.com", title="tiktok reels viral video") for i in range(10)]
        out = ku.score_and_dedup(es, set(), limit=3)
        assert len(out) == 3

    def test_dedups_within_batch(self):
        e1 = self._entry("https://a.com", title="tiktok reels viral video")
        e2 = self._entry("https://a.com", title="short-form video retention")
        out = ku.score_and_dedup([e1, e2], set())
        assert len(out) == 1  # second is a duplicate of the first within the batch


# --------------------------------------------------------------------------- #
# append_entries (real filesystem, temp brain)
# --------------------------------------------------------------------------- #
class TestAppendEntries:
    def test_writes_dated_block(self, tmp_path):
        brain = tmp_path / "BRAIN.md"
        brain.write_text("# Brain\n\nseed\n", encoding="utf-8")
        e = ku.Entry(
            title="Short-form retention",
            authors="Doe, J.",
            year="2026",
            venue="arXiv",
            url="https://arxiv.org/abs/2405.12345",
            abstract="",
        )
        e.relevance = 0.5
        e.hash = ku.url_hash("https://arxiv.org/abs/2405.12345")
        n = ku.append_entries(str(brain), [e])
        assert n == 1
        txt = brain.read_text(encoding="utf-8")
        assert "### Auto-crawl" in txt
        assert "https://arxiv.org/abs/2405.12345" in txt
        assert f"<!--hash:{e.hash}-->" in txt

    def test_noop_when_empty(self, tmp_path):
        brain = tmp_path / "BRAIN.md"
        brain.write_text("# Brain\n", encoding="utf-8")
        before = brain.read_text(encoding="utf-8")
        assert ku.append_entries(str(brain), []) == 0
        assert brain.read_text(encoding="utf-8") == before


# --------------------------------------------------------------------------- #
# main() integration (offline, no fetch)
# --------------------------------------------------------------------------- #
class TestMain:
    def test_dry_run_missing_brain_returns_zero(self, tmp_path, monkeypatch, capsys):
        # No network: stub fetch_entries to return one relevant entry.
        monkeypatch.setattr(ku, "fetch_entries", lambda: [
            ku.Entry("tiktok reels viral video", "-", "2026", "x", "https://e.com")
        ])
        rc = ku.main(["--dry-run", "--brain", str(tmp_path / "MISSING.md")])
        assert rc == 0
        out = capsys.readouterr().out
        assert "https://e.com" in out

    def test_missing_brain_non_dry_run_returns_two(self, tmp_path, monkeypatch):
        monkeypatch.setattr(ku, "fetch_entries", lambda: [])
        rc = ku.main(["--brain", str(tmp_path / "MISSING.md")])
        assert rc == 2

    def test_dry_run_dedups_existing(self, tmp_path, monkeypatch, capsys):
        url = "https://dup.com"
        brain = tmp_path / "BRAIN.md"
        brain.write_text(f"# Brain\n\nold <!--hash:{ku.url_hash(url)}-->\n", encoding="utf-8")
        monkeypatch.setattr(ku, "fetch_entries", lambda: [
            ku.Entry("tiktok reels viral video", "-", "2026", "x", url)
        ])
        rc = ku.main(["--dry-run", "--brain", str(brain)])
        assert rc == 0
        # duplicate dropped -> nothing printed as a candidate line
        out = capsys.readouterr().out
        assert "https://dup.com" not in out

    def test_live_append_writes_and_returns_zero(self, tmp_path, monkeypatch):
        brain = tmp_path / "BRAIN.md"
        brain.write_text("# Brain\n\nseed\n", encoding="utf-8")
        monkeypatch.setattr(ku, "fetch_entries", lambda: [
            ku.Entry("tiktok reels viral video trends", "-", "2026", "x", "https://new.com")
        ])
        rc = ku.main(["--brain", str(brain)])
        assert rc == 0
        txt = brain.read_text(encoding="utf-8")
        assert "### Auto-crawl" in txt
        assert "https://new.com" in txt
