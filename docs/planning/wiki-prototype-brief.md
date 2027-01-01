# Wiki Reader Prototype Brief

**Status:** Approved by the project owner on 1 January 2027, before any code was written. See DEC-011 in the [decision log](decision-log.md). The results are in the [prototype README](../../prototypes/wiki-reader/README.md).

**Prepared:** 1 January 2027 by Claude Code. **Owner:** CMR project owner.

## 1. Purpose

Build a small, local Wiki reader with made-up content, to answer three questions before the Wiki is specified further:

1. Can a reader see the source of each claim without the page becoming cluttered?
2. Does one model of article, claim, source and revision work for different kinds of article?
3. Which fields or states are missing from the current [Wiki](../WIKI_EDITORIAL_AND_CONTENT_GOVERNANCE_SPECIFICATION.md) and [Data Foundation](../CMR_DATA_FOUNDATION_SPECIFICATION.md) specifications?

A mockup cannot answer these, because they depend on real search, keyboard use and linked records. The answers feed 27-04, 27-07 and 27-08.

## 2. Scope

| Included | Excluded |
|---|---|
| Four fictional articles: a road, a bridge, a station and a historical subject | Real places, sources, people or data |
| Article page with sources for each claim | Editing, accounts and public contributions |
| Revision history with a comparison of two versions | Database, backend and APIs |
| One disputed claim and one correction | Maps, images and navigation |
| Search by name and alias, with or without accents | Translation, branding and final visual design |

## 3. Pass criteria

| ID | Criterion | Checked by |
|---|---|---|
| C1 | A reader can go from search to an article, open a claim's source and return, with no dead end. | Test and owner |
| C2 | Every factual claim shows a source or a clear "no source" label. | Test |
| C3 | Two revisions can be compared, and the reason for the change is visible. | Test and owner |
| C4 | The disputed claim shows both versions and why neither was accepted. | Test and owner |
| C5 | Search finds names with and without accents and by alias, and explains when nothing is found. | Test |
| C6 | All four articles use the same shared fields, plus sections of their own. | Test |
| C7 | Everything works by keyboard. The automated accessibility check reports no violations, and contrast is checked by hand. | Test and manual check |
| C8 | The running prototype contacts no other computer. | Network check |
| C9 | Every page says that it is experimental and that its content is made up. | Test |

The prototype succeeds if it answers the three questions, even when a criterion fails. Failures are recorded, not hidden.

## 4. Workspace and packages

- **Folder:** `prototypes/wiki-reader/`, with its own ignore file for packages and build output. No other project file depends on it.
- **Technology:** TypeScript, React and Vite, as in the [approved baseline](../TECHNOLOGY_STACK_AND_FRAMEWORKS.md). Content is stored in local JSON files.
- **Source:** the public npm registry. The laptop already has a suitable Node.js version.

| Use | Packages (exact versions) |
|---|---|
| In the prototype | `react` 19.3.1, `react-dom` 19.3.1 |
| Build | `vite` 8.4.6, `@vitejs/plugin-react` 6.4.0, `typescript` 7.1.2, `@types/react` 19.3.4, `@types/react-dom` 19.3.0 |
| Tests | `vitest` 5.1.2, `jsdom` 31.3.0, `@testing-library/react` 16.3.3, `axe-core` 4.14.1 |

These 11 packages bring the total to 90 on this laptop, about 119 MB unpacked. Allow up to 400 MB with the download cache and build output. Free disk space is far above the 5 GB reserve. None of the 90 declares an install script, and scripts stay disabled. All have open licences. Three build or test packages use MPL-2.0 and are not part of the prototype's own code. These figures come from registry metadata on 1 January 2027.

## 5. Prototype conditions

The [supervised workflow](../SUPERVISED_DEVELOPMENT_WORKFLOW.md) sets eight conditions.

| Condition | How it is met |
|---|---|
| 1. Bounded purpose, owner, scope and criteria | Sections 1 to 3 |
| 2. Needed to test an assumption | Section 1. It also tests part of assumption A6. |
| 3. Workspace, packages and storage identified | Section 4 |
| 4. Synthetic data only | All content is fictional and labelled as such |
| 5. Local and isolated | It runs on this laptop only. The network is used once, to download the packages. |
| 6. No effect on other systems or data | Everything stays in its own folder |
| 7. Tests, limits, clean-up and rollback documented | Section 6 |
| 8. Labelled experimental | Criterion C9 and the folder's README |

## 6. Tests, limits and clean-up

- **Tests:** automated tests for the criteria marked "Test", then a manual check in a browser. The existing 139 tests and the documentation audit must still pass.
- **Limits:** the result says nothing about real content quality, performance at scale, security or public readiness. The code may be thrown away.
- **Clean-up:** downloaded packages and build output can be recreated. They are deleted only with the owner's approval.
- **Rollback:** remove the folder. Nothing else changes.
- **Stop rule:** stop and ask the owner if the work needs another package, a backend or real data, or takes more than two hours of Claude Code time.

**Estimate:** 30–60 minutes of Claude Code time and 20–30 minutes of owner review. This is a rough guess, because CMR has no earlier prototype to compare with.

## 7. Approval

The approval of this brief allows these four things, recorded as DEC-011:

1. Build this prototype before 27-02. This changes the order in DEC-006, but no target window. It is also the trigger for RISK-008, so the conditions in section 5 are recorded before any code is written.
2. Download the packages in section 4 from the npm registry.
3. License the prototype code under Apache-2.0, and add `prototypes/` to [LICENSING.md](../../LICENSING.md).
4. Keep the result uncommitted until the owner has reviewed it.

It does not approve the Wiki application, real data, deployment, public access or a release. Milestones 27-13 and 27-14 stay in March.

**Related finding:** the task list for 27-13 describes route calculation, although its expected outcome is a Wiki prototype. It should be corrected in 27-03, together with 27-12.

## 8. Extension

The project owner approved this extension on 1 January 2027, before its code was written. See DEC-012.

| Added | Limits |
|---|---|
| A fifth fictional article, about a town | The same shared fields, sources and history as the other articles |
| One drawn picture for each article | Drawn in code for this prototype. Each shows its creator, licence and the label "drawing". No photos. |
| One drawn map of the invented area | Not to scale and without coordinates. No map data, map library or map service. |

The pass criteria in section 3 apply to all five articles. Two criteria are added:

| ID | Criterion | Checked by |
|---|---|---|
| C10 | Every picture and the map have a text description, a credit and a label that says they are drawings. | Test |
| C11 | The map marks the subject of the article and links to the other articles by keyboard, also on a phone. | Test and manual check |

Where sections 2 and 3 name four articles or exclude maps and images, this extension takes priority. The conditions, packages, stop rule and rollback do not change.
