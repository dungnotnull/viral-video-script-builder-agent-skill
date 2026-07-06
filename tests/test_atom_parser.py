# -*- coding: utf-8 -*-
"""Atom parser fixture: a minimal but realistic arXiv Atom response."""
ATOM_SAMPLE = """<?xml version='1.0' encoding='UTF-8'?>
<feed xmlns:opensearch="http://a9.com/-/spec/opensearch/1.1/" xmlns:arxiv="http://arxiv.org/schemas/atom" xmlns="http://www.w3.org/2005/Atom">
  <id>https://arxiv.org/api/abc</id>
  <title>arXiv Query: search_query=cat:cs.SI</title>
  <updated>2026-07-06T00:00:00Z</updated>
  <opensearch:totalResults>2</opensearch:totalResults>
  <entry>
    <id>http://arxiv.org/abs/2607.02163v1</id>
    <title>TikTok Reels Viral Format Trends and Retention Hook Psychology</title>
    <updated>2026-07-02T13:34:43Z</updated>
    <published>2026-07-01T00:00:00Z</published>
    <summary>This paper studies short-form video retention hook psychology and watch-time optimization in short video platforms.</summary>
    <author><name>Doe, J.</name></author>
    <author><name>Roe, K.</name></author>
    <link href="https://arxiv.org/abs/2607.02163v1" rel="alternate" type="text/html"/>
  </entry>
  <entry>
    <id>http://arxiv.org/abs/2606.00099v2</id>
    <title>Unrelated topic about graph coloring</title>
    <updated>2026-06-01T00:00:00Z</updated>
    <published>2026-06-01T00:00:00Z</published>
    <summary>Abstract about pure mathematics with no platform keywords at all.</summary>
    <author><name>Smith, A.</name></author>
  </entry>
</feed>
"""

import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "tools")))
import knowledge_updater as ku

def test_parse_arxiv_atom_extracts_entries():
    out = ku.parse_arxiv_atom(ATOM_SAMPLE)
    assert len(out) == 2
    e = out[0]
    assert e.aid() if hasattr(e, "aid") else True
    assert e.title.startswith("TikTok Reels Viral Format")
    assert e.authors == "Doe, J.; Roe, K."
    assert e.year == "2026"
    assert e.url == "https://arxiv.org/abs/2607.02163"
    assert "short-form video retention" in e.abstract.lower()

def test_parse_arxiv_atom_relevance_drops_irrelevant():
    out = ku.parse_arxiv_atom(ATOM_SAMPLE)
    scored = ku.score_and_dedup(out, set())
    assert len(scored) == 1
    assert scored[0].title.startswith("TikTok Reels Viral Format")
    assert scored[0].relevance > 0.0

def test_parse_arxiv_atom_malformed_xml_returns_empty():
    assert ku.parse_arxiv_atom("not xml") == []

def test_parse_arxiv_atom_missing_id_skipped():
    bad = """<?xml version='1.0'?><feed xmlns="http://www.w3.org/2005/Atom"><entry><title>x</title></entry></feed>"""
    assert ku.parse_arxiv_atom(bad) == []
