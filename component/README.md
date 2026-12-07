# Daniel’s component: read-only library evidence desk

This is a separately prepared component for the existing **Megan + Daniel Lecture to Learning** project, not a second group backend. AI assisted with implementation and automated checks. Daniel's personal walkthrough and Megan’s integration review remain pending.

## What the component adds

- Side-by-side published extract and cited source passage.
- Exact-wording checks, missing-citation flags and duplicate-passage-ID flags.
- Source/version/text filters and explicit no-result states.
- Read-only loading with `credentials: omit`; no editing/approval/publication controls.
- A clearly labeled saved synthetic-output snapshot for a standalone static preview.

An exact match is a provenance check, not a truth check or proof that a human reviewed the material. Snapshot mode does not establish the server's current state.

## Run separately and combine locally

```sh
python -X utf8 component/preview.py --shared-checkout /path/to/lecture-to-learning --port 8092
```

Open http://127.0.0.1:8092/review.html?demo=snapshot for the explicit saved example. The adapter serves the existing app using a separate local SQLite database in this repository's ignored runtime directory. It does not change the shared checkout or its release manifest, and it never connects to Megan's hosted database.

Use UTF-8 mode on Windows so the shared application's text reads preserve the synthetic source's punctuation and time labels. For byte-based release verification, also preserve the Git source's LF bytes; automatic CRLF checkout conversion can otherwise produce a runtime mismatch without a source-code edit. The adapter does not regenerate the manifest to hide that mismatch.

To exercise real integration, open the teacher test workspace at http://127.0.0.1:8092/, import the synthetic fixture and approve a guide. Copy the workspace ID from its read-only library link, then open `http://127.0.0.1:8092/review.html?library=WORKSPACE_ID`. The component reads the existing `/api/library/WORKSPACE_ID` endpoint. Repeat a source correction and reload: withdrawn items must disappear. This is a local rehearsal, not a claimed human peer review.

## Integration proposal for Megan

Review these files and the recorded tests before adopting them. To integrate into the shared app, serve the three assets and page from explicit allowlisted GET routes (as the local adapter does) and add a link from the existing read-only library using its workspace ID. Do not expose teacher cookies or add mutation endpoints. Add adopted files to a **new** release manifest/version and rerun the shared unit/integration/browser checks; do not overwrite the existing pinned release or regenerate its manifest to hide changes.

The adapter is for local testing only. It binds to loopback and does not alter a server, proxy, domain or deployment. The shared group's current app remains https://lecture.megan373lab.xyz/ .
