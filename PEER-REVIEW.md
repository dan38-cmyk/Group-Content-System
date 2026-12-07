# Peer review and response

Ask a real peer to follow the PostgreSQL source-to-card trace, question one unsupported assumption/tradeoff and inspect whether the five checks would catch incorrect or missing evidence.

- Reviewer and actual review link: Pending.
- Actual feedback: Pending.
- Daniel/team decision and reason: Pending.
- Changed files and commit link: Pending.
- Check/retest input, expectation and result: Pending.
- GitHub issue closure: Pending; no issue has been fabricated.

If nobody responds, retain these gaps. A request for review is not a completed review. Record only actual outreach if Daniel supplies it, and do not claim the reviewer is a project teammate unless confirmed.

## December 6: evidence-desk peer issues

Megan reviewed the separate component and filed [stale evidence #1](https://github.com/dan38-cmyk/Group-Content-System/issues/1), [missing question prompts #2](https://github.com/dan38-cmyk/Group-Content-System/issues/2) and [invalid library links #3](https://github.com/dan38-cmyk/Group-Content-System/issues/3).

Changes: clear the current record at reload start and disable filters until a successful response; render/search published question prompts separately from source quotations; distinguish missing and malformed library IDs and require `?demo=snapshot` for the saved example. Component and static-preview assets match.

Actual AI-run Chromium checks: five scenarios passed, including successful load ? failed reload ? filters ? recovery; actual shared-backend guide/question-set output, prompt search and citations; malformed/empty/unknown IDs; anonymous valid live links; source withdrawal plus network failure; explicit saved demo and narrow layout. Synthetic local data only. See [check receipt](evidence/review-fixes.json). Reproduce with Playwright/Chromium: `python tests/review_browser.py /path/to/lecture-to-learning`.

Pending: branch publication, Megan?s same-task retry, shared integration/new release and issue closure. No hosted release was changed or human retry invented.
