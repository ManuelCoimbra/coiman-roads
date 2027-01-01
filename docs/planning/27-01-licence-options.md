# Milestone 27-01: Project Licence Options

**Status:** The package in section 6 was approved by the project owner on 1 January 2027. See DEC-008 in the [decision log](decision-log.md). [LICENSING.md](../../LICENSING.md) states the licences that apply.

**Task:** CMR-0005 in the [27-01 task list](milestones/2027-H1-parents-01.md#parent-27-01), as required by DEC-007 in the [decision log](decision-log.md).

**Prepared:** 1 January 2027 by Claude Code, from repository documents and the official sources in section 8.

This document summarises published licence terms. It is not legal advice, and no legal reviewer is appointed. Section 7 states when a legal review is recommended.

## 1. Decision needed

When this document was prepared, the repository was public and described as open source on GitHub, but it had no licence. Without one, default copyright applies. Other GitHub users may view and fork the repository, but they have no general permission to use, change or share its content [1][2]. RISK-006 in the [risk register](risk-register.md) covers this mismatch.

The decision has three parts, because one licence does not suit all three:

| Part | Exists today | Where |
|---|---|---|
| Code | Yes. Python audit tools that use only the standard library. | `cmr_audit/`, `scripts/`, `tests/`, `config/`, `.github/` |
| Documentation and research records | Yes | `docs/`, `data/research/` and the Markdown files in the root folder |
| Map data | No. CMR has no map dataset. | Not applicable |

Wiki articles do not exist yet either. Their licence belongs to milestones 27-08 and 27-11.

## 2. Decision criteria

1. It matches the public description, or the description changes. An open source licence may not exclude business use or any other field of use [3]. My reading is that a non-commercial licence therefore does not qualify.
2. It respects source terms, especially ODbL for OpenStreetMap and CC BY for Portuguese public data.
3. It allows the planned web, Android and iOS clients.
4. It makes contribution terms clear before the first outside contribution.
5. It keeps later choices open.

Criterion 5 matters most now. A published version stays available under the licence it was released with: Creative Commons licences cannot be withdrawn while their terms are followed [4]. A sole copyright holder can choose another licence for later versions. Once other people contribute, they may need to agree [5].

## 3. Code

| Option | Others must share changed source | Applies to hosted services | Express patent grant | Main effect for CMR |
|---|---|---|---|---|
| MIT | No | No | No | Shortest and simplest |
| Apache-2.0 | No | No | Yes | Also covers contributions and excludes trademark rights [6] |
| MPL-2.0 | Yes, for files that contain MPL code [7] | No | Yes | Middle option. Can be combined with closed code. |
| AGPL-3.0 | Yes | Yes | Yes | Strongest sharing duty |
| EUPL-1.2 | Yes | Yes | Yes | Similar aim, with an official Portuguese text [8] |

The licence comparison comes from [9].

- **Compatibility:** Apache-2.0 code can be used in GPLv3 projects, but GPLv3 code cannot be used in Apache-2.0 projects [10].
- **App stores:** in 2010 the Free Software Foundation said that Apple's App Store terms conflicted with the GPL [11]. I found no newer statement. A sole copyright holder can still publish its own app under other terms, but outside contributions would complicate that.

**Recommendation: Apache-2.0** for the current code. It allows wide reuse, includes an express patent grant and sets contribution terms. I found no app store conflict for it, but did not check current store terms. The current code is only internal audit tooling, so little is lost by being permissive. Confirm the choice again before the first product code in 27-13.

**Choose AGPL-3.0 or EUPL-1.2 instead** if it matters more that anyone who hosts a changed CMR must share their changes.

## 4. Documentation and research records

| Option | Reuse allowed | Duty for others | Main effect for CMR |
|---|---|---|---|
| CC0 | Yes | None | No credit required |
| CC BY 4.0 | Yes, including commercial | Give credit and state changes | Simple, and already used by several CMR sources |
| CC BY-SA 4.0 | Yes, including commercial | Give credit, and share adaptations under the same terms | Matches Wikipedia's text licence [12] |
| CC BY-NC 4.0 | Non-commercial only | Give credit | Conflicts with an open source description |

CC BY 4.0 and CC BY-SA 4.0 also cover EU database rights [13][14], which matters for the research registers. Creative Commons does not recommend its licences for software [4], so code needs its own licence.

**Recommendation: CC BY 4.0.** Credit is kept, and reuse stays simple.

**Choose CC BY-SA 4.0 instead** if adaptations must stay open. Text copied from Wikipedia can only be used under its own share-alike terms, whichever option is chosen here. This should be decided for Wiki articles separately.

## 5. Map data

No dataset exists, so no licence is needed yet. The choice depends on which sources CMR uses:

| Source used | Effect on CMR data |
|---|---|
| OpenStreetMap (ODbL 1.0) | A public database derived from it must use ODbL or a compatible licence. The derived database, or its changes, must be offered to others [15]. |
| CC BY 4.0 public data | Credit is required. The OpenStreetMap Foundation does not accept CC BY data into OpenStreetMap without an explicit waiver [16]. |
| CC0 data | No duty to others. The publisher must actually hold the rights. |
| CMR's own surveys | The owner can choose freely. |

Nine of the 12 open-licensed source entries in the CMR registers use CC BY 4.0, and three use CC0. Mixing CC BY data and OpenStreetMap data in one database therefore needs a documented review, as the [data standards](../DATA_STANDARDS.md) already require.

Keeping sources separate reduces the problem. Under the OpenStreetMap Foundation's guideline, share-alike stays limited to the OpenStreetMap parts when the databases are independent, or when a whole feature type in a region comes from only one source. Merging two sources for the same feature type in the same region is not covered by that guideline [17]. A map image made from ODbL data can have another licence, but it needs a notice that names the source and the ODbL [15].

**Recommendation: choose no map data licence now, and adopt three rules.**

1. Keep each source in its own layer, with its licence recorded.
2. Publish any layer derived from OpenStreetMap under ODbL 1.0.
3. Decide the licence for CMR's own data before the first dataset is published, and no later than 27-15 if that prototype is to be shared. The candidates are ODbL 1.0 and CC BY 4.0.

## 6. Recommended package

| Part | Recommendation | Confirm again |
|---|---|---|
| Code | Apache-2.0 | Before the first product code in 27-13 |
| Documentation and research records | CC BY 4.0 | When Wiki articles are licensed in 27-08 or 27-11 |
| Map data | No licence yet, with the three rules in section 5 | Before any dataset is published |

The alternative was to choose no licence, stop describing the repository as open source and hold outside contributions.

The approved package adds the licence texts, states which folders each one covers, excludes third-party material, and adds contribution terms to [CONTRIBUTING.md](../../CONTRIBUTING.md). Once a repository has a licence notice, GitHub's terms place new contributions under the same licence unless another agreement applies [18].

## 7. Limits and open points

- **Third-party material:** a CMR licence can cover only rights that the owner holds. It cannot relicense quoted text, source metadata or data owned by others.
- **AI-assisted content:** most documents and code were prepared with AI tools. How far copyright protects such content was not researched, and it may limit what a licence can enforce.
- **Evidence gaps:** the GNU website could not be reached, so GPL statements rely on the other sources listed. The EU Database Directive text did not load, so database rights were checked on the EU's summary page [19]. Wikipedia's terms were read through an automated summary.
- **Legal review:** recommended before the first dataset is published, before app store distribution, and before OpenStreetMap data is combined with other sources.

**Questions for the project owner**

1. **Package. Decided on 1 January 2027.** The package in section 6 is approved without changes.
2. **Name. Decided on 1 January 2027.** The copyright holder is shown as `ManuelCoimbra`, the GitHub account name.

## 8. Sources

All were accessed on 1 January 2027.

1. [GitHub: licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)
2. [Choose a License: no licence](https://choosealicense.com/no-permission/)
3. [Open Source Initiative: Open Source Definition](https://opensource.org/osd)
4. [Creative Commons: FAQ](https://creativecommons.org/faq/)
5. [Open Source Guides: legal](https://opensource.guide/legal/)
6. [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0)
7. [Mozilla: MPL 2.0 FAQ](https://www.mozilla.org/en-US/MPL/2.0/FAQ/)
8. [European Commission: EUPL 1.2 texts](https://interoperable-europe.ec.europa.eu/collection/eupl/eupl-text-eupl-12)
9. [Choose a License: appendix](https://choosealicense.com/appendix/)
10. [Apache: GPL compatibility](https://www.apache.org/licenses/GPL-compatibility.html)
11. [Free Software Foundation: App Store enforcement, May 2010](https://www.fsf.org/blogs/licensing/more-about-the-app-store-gpl-enforcement)
12. [Wikimedia Foundation: Terms of Use](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use)
13. [CC BY 4.0 legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en)
14. [CC BY-SA 4.0 legal code](https://creativecommons.org/licenses/by-sa/4.0/legalcode.en)
15. [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/)
16. [OpenStreetMap Foundation: licence compatibility](https://osmfoundation.org/wiki/Licence/Licence_Compatibility)
17. [OpenStreetMap Foundation: collective database guideline](https://osmfoundation.org/wiki/Licence/Community_Guidelines/Collective_Database_Guideline_Guideline)
18. [GitHub: Terms of Service, section D.6](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service)
19. [Your Europe: database protection](https://europa.eu/youreurope/business/running-business/intellectual-property/database-protection/index_en.htm)
