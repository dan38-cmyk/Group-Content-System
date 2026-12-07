# Data Learning Library — Group Content System

## Current group contribution · Lecture to Learning

Megan and Daniel’s current shared project is **[Lecture to Learning](https://github.com/mtm5913/lecture-to-learning)**, with a [working hosted release](https://lecture.megan373lab.xyz/). The Data Learning Library proposal below is historical design input, not the current team’s full implementation status.

Daniel’s separately prepared **[library evidence desk component](component/README.md)** adds side-by-side citation checking and source/version filters. [Review-ready handoff, actual AI cross-checks and remaining personal work](REVIEW-READY.md). A [static component preview](docs/reader-review.html?demo=snapshot) contains a clearly labeled saved synthetic-output snapshot; the local adapter can exercise the component against the shared app without changing its release.

**Integration status:** Pending Megan’s review and shared integration. Preparation is AI-assisted and is not a completed peer review or a claim that Daniel personally ran the recorded automated tests. The older no-partner status below belongs to the original proposal.

## Historical Plan

**Review 1 / Plan.** Educational-content publishing: contributors prepare source-backed SQL/pandas learning cards; a different reviewer approves them before publication. Proposed behavior, not a built content system.

**Team status:** Daniel prepared this proposal with AI assistance. Partner agreement, a named second owner/reviewer and real peer feedback are pending. No instructor-approved solo exception is claimed.

## Review index

- [Plan: problem, sources, alternatives, workflow, trace, five stories and proposed ownership](RESEARCH.md)
- [Source observations and verification limits](SOURCE-REVIEW.md)
- [Actual checks versus planned tests](CHECKS.md)
- [Contributions and AI assistance](LEARNING.md)
- [Peer feedback / decision / revision record](PEER-REVIEW.md)
- [Canvas submission draft](SUBMISSION.md)

## Browse the plan

```sh
python build.py
python -m http.server 8012 --directory docs
```

Open http://localhost:8012. Python standard library only; no Node, API key or extra packages. Stop with Ctrl+C.

Optional GitHub Pages: **Settings → Pages → Deploy from a branch → main → /docs → Save**. Expected URL after successful publication: https://dan38-cmyk.github.io/Group-Content-System/ . This is not claimed live until verified. It hosts the plan, not the proposed application.

## Changed / checked / next

- Changed: standalone proposal and research site prepared at Daniel’s request. Existing individual research and Studio repositories are separate.
- Checked: AI re-read original source pages; static build and presentation checks are recorded in CHECKS.md. No proposed content-system behavior has been executed.
- Next: verify source claims yourself; get partner agreement and actual peer feedback; update ownership/decisions; submit actual contribution links with limitations disclosed.
