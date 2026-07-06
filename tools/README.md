# tools/ — Supporting pipeline for the Viral Short-form Video Script Builder (Skill #149)

`knowledge_updater.py` grows `SECOND-KNOWLEDGE-BRAIN.md` with dated, deduped, relevance-scored entries from ArXiv (cs.SI, cs.HC) and authoritative web sources.

## Install
```bash
pip install -r tools/requirements.txt
```
`crawl4ai` and `httpx` are optional; if neither is available the tool logs and exits 0 (graceful degradation) so the skill keeps working off the existing knowledge base.

## Usage
```bash
# Live crawl + append (run weekly via cron)
python tools/knowledge_updater.py

# Preview what would be appended without writing
python tools/knowledge_updater.py --dry-run

# Cap appended entries
python tools/knowledge_updater.py --limit 5

# Override brain file path
python tools/knowledge_updater.py --brain /path/to/SECOND-KNOWLEDGE-BRAIN.md

# Debug logging
python tools/knowledge_updater.py --verbose
```

## Tests
```bash
python -m pytest tests/test_knowledge_updater.py -q
```

## Exit codes
- `0` success (including degraded "0 new entries" runs).
- `2` brain file missing/unreadable (non-dry-run).
