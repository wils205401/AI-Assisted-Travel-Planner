# Operation Log

Append-only record of all wiki operations. Each entry is grep-parseable via `## [YYYY-MM-DD]`.

---

## [2026-04-18] schema-update | Added profiles/ + trips/ architecture
- profiles/me.md created with all preference dimensions (budget, style, interests, constraints, seasonality)
- profiles/companions/ directory created
- trips/ directory created (replaces wiki/itineraries/)
- CLAUDE.md updated: Generate Itinerary, Update Profile operations added
- Seasonality section now mandatory on all destination pages
- Trip files template updated with Seasonality Verdict block

## [2026-04-18] schema-update | Added Research operation + workflow reference
- Research operation defined: online fallback (WebSearch + WebFetch) for queries not covered by wiki
- Best-workflow quick reference table added to CLAUDE.md
- No separate research agent needed — research is built into Query flow

## [2026-04-18] setup | Wiki initialised
- Schema written to CLAUDE.md
- wiki/index.md created
- wiki/log.md created
- wiki/overview.md created
- Directory structure established: raw/, raw/assets/, wiki/destinations/, wiki/concepts/, wiki/logistics/, wiki/itineraries/, wiki/sources/
- Pages created: 3 (index, log, overview)
- Pages updated: 0
