# Multi-Provider Architecture

## Design Pattern: Provider Aggregator

```
User Query
    │
    ▼
┌─────────────┐
│ Orchestrator │ ← search.py (main entry)
└──────┬──────┘
       │ ThreadPoolExecutor (concurrent)
       ├──────────────┐
       ▼              ▼
┌────────────┐ ┌────────────┐
│  Provider  │ │  Provider  │
│   (Wiki)   │ │   (News)   │
└──────┬─────┘ └──────┬─────┘
       │              │
       ▼              ▼
┌─────────────────────────┐
│   Merged Results (JSON) │
└─────────────────────────┘
```

## Adding a New Provider

1. Create a function with signature: `def my_provider(query) -> list[dict]`
2. Return format: `[{"source": "provider_name", "title": "...", "link": "..."}]`
3. Always wrap in try/except, return `[{"source": "...", "error": str(e)}]` on failure.
4. Add to `search_all()` ThreadPoolExecutor futures.
5. Add to argparse choices.

## Principles
- Each provider is independent (no shared state).
- Failure in one provider does not affect others.
- All providers run concurrently for speed.
- Consistent output format across all providers.
