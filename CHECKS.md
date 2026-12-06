# Actual presentation checks

- Standalone build: passed using Python standard library; no dependency installation.
- Real Chromium: page served successfully; section navigation targets resolved; search returned a matching section and followed its anchor.
- Desktop (1280px) and narrow (390px) screenshots captured; narrow document overflow assertion passed. No JavaScript page errors observed.
- These checks exercise the research presentation only. No RAG import, embedding, retrieval, generation or hosting check has run.
- Independent source verification and actual peer feedback/response remain pending.

Group-specific limit: no source import, editorial review enforcement, card publication, source-change invalidation or content retrieval has been executed. Those five stories remain planned. See SOURCE-REVIEW.md for AI source-reading observations; independent learner verification and peer feedback are pending.

## Current component preparation · December 6, 2026

The current shared project is Lecture to Learning; older Plan limits above retain their historical context. The original shared release passed 13 unit tests and [36 local integration assertions](evidence/ai-local-shared-release.json) after using exact committed file bytes to avoid Windows line-ending conversion. Daniel’s separate read-only component passed [8 local Chromium assertions](evidence/component-browser.json), including real local shared-backend integration, citation defect fixtures, filters and source-change withdrawal. AI performed these checks; no new learner/peer observations or hosted component deployment are claimed. [Full handoff](REVIEW-READY.md).
