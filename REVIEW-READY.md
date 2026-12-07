# Daniel’s component and shared-project handoff · December 6, 2026

## Current project and scope

The agreed group project is [Megan and Daniel’s Lecture to Learning](https://github.com/mtm5913/lecture-to-learning), with [the hosted teacher desk](https://lecture.megan373lab.xyz/) and [approved synthetic output](https://lecture.megan373lab.xyz/library/JWLJHSWfASrYsEYtM6ZIuA). This repository preserves Daniel’s original learning-library proposal and now contains his separately prepared **read-only library evidence desk** component. It is not a competing group product or a claim to have built Megan’s implementation.

The message exchange supplied by Daniel confirms agreement to prepare distinct pieces and combine them so contributions are clearer. No unprovided task assignment or completed human check is inferred. The new code and automated checks were prepared by AI at Daniel’s request; Daniel’s personal demonstration and understanding remain to be observed.

## Open Daniel’s component

- [Static component preview](https://dan38-cmyk.github.io/Group-Content-System/reader-review.html?demo=snapshot) after this branch is adopted into the Pages source. Until then this is an expected URL, not a verified deployment.
- [Component source and local live-adapter instructions](component/README.md).
- `docs/reader-review.html`: separately runnable, read-only preview using a labeled snapshot of actual approved synthetic output. This snapshot is not a newly generated answer or a current server-state assertion.
- `component/preview.py`: integrates the page with the existing shared backend in a **local disposable workspace**, without editing the shared checkout or deployed release. It accepts `--shared-checkout` and `--port`.

## What Megan can review before combining

1. Does the side-by-side extract/source comparison make source support easier to inspect?
2. Are source/version filters, empty/error states and mobile citations usable?
3. Does the page clearly distinguish a saved snapshot, current server data and factual correctness?
4. Are missing passages, duplicate IDs and changed wording flagged? These are provenance checks, not semantic truth judgments.
5. Adopt the component through explicit same-origin static routes and a link from the existing library, then create a **new** release manifest/version and rerun shared checks. Keep the old tagged release intact.

The component has no mutation controls and sends read requests without teacher cookies. A public read-only link does not grant edit permission. No server, domain, proxy or deployment change was made for this preparation.

## Actual AI cross-check of Megan’s existing release

- Cloned the current shared repository and inspected its Build and Checked release records.
- Confirmed the public `/api/version` reports `checked-release-2026-12-04`, `integrity_ok: true`, with the recorded fingerprint.
- On Windows, the initial checkout’s automatic CRLF conversion made byte hashes differ. Restoring exact bytes from matching Git blobs resolved the environment mismatch; the pinned manifest and assertions were unchanged.
- **13 unit tests passed**, including runtime tamper detection.
- **36/36 local integration assertions passed** against the original shared app and an empty disposable database. [Raw expected/actual results](evidence/ai-local-shared-release.json). They cover import/deduplication, input rejection, source trace, private drafts, review permissions, filters, source revision and stale-output withdrawal.
- These are AI-executed checks assisting Daniel. They do not establish that Daniel personally performed the walkthrough or constitute independent peer review. The adapter/component is checked separately in the component-browser record.

## Your own remaining group work

Run the actual teacher → approved library path yourself and report one concrete observation about a citation, version filter or source change. Rehearse explaining why the selected release uses exact extraction and lexical/full-context approaches rather than vector/graph retrieval. Review Megan’s work and ask her to inspect this component before integration. Record actual reviewer task/issue/fix/retry in the shared record. No invented observations should fill those fields.

## Links for your three group checkpoint submissions

- [Build](https://github.com/mtm5913/lecture-to-learning/blob/main/docs/BUILD.md).
- [Checked release](https://github.com/mtm5913/lecture-to-learning/blob/main/docs/CHECKED-RELEASE.md).
- Improve: use the shared record’s actual Improve section after real peer feedback, a change and retry are recorded. Do not mark it complete based on this preparation.
- Your final submission must be your portfolio’s **group-project article**, with the hosted app, code, actual issue/change and personal contribution links—not this old proposal alone.

Each checkpoint needs your actual contribution line. The class demo must finish by December 10, 2:20 p.m. Eastern; the group review evidence entries are due December 11, 11:59 p.m. Eastern. Class presentation, personal explanation, real peer review and Canvas submission are human actions still pending.
