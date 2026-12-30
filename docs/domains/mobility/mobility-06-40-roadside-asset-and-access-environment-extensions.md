# Additional Mobility Services Specification: Part 6

## 40. Roadside asset and access-environment extensions

Extend Infrastructure Monitor and the shared map model to support roadside drainage and vegetation assets where authoritative inventories exist.

Drainage records may include asset type, location, catchment or connected road segment, responsible maintainer, inspection and maintenance dates, reported blockage, condition evidence and source. Link drainage assets to flood-prone locations and verified road impacts without treating a mapped flood-risk area as a current road closure. Separate observed flooding, official warnings, historical flood extent and modelled risk.

Vegetation records may include tree or vegetation type where known, roadside location, responsible authority, inspection or pruning history, maintenance status and verified effects on signs, sight lines, crossings, lighting or road access. A tree inventory does not establish that visibility is obstructed. Obstruction claims require dated evidence and a suitable review process.

Both domains must preserve asset ownership, source licence, inspection provenance, temporal history and confidence. Do not publish sensitive infrastructure details or infer structural condition from incomplete records. These extensions do not replace road-authority asset-management systems.

## 41. Portuguese toll rules and legal benefit integration

The authoritative Portuguese statutory source register is [section 23, Portuguese Toll Rules](../../data/portugal/legal-tolls-and-audio.md#23-portuguese-toll-exemptions-reductions-and-temporary-suspensions). It owns the legal acts, exact affected road sections, eligibility conditions, effective dates, conditional expiry events, evidence requirements and legal-source references. Keep historical and future-effective rule versions there. Verify the current published law and official concession terms before changing a rule's active status.

This mobility specification owns the shared capability requirements for representing and consuming toll benefits. Model each benefit as a typed, versioned rule linked to the applicable road segment, vehicle category, person or organisation, credential, permit and journey-cost record.

Preserve:
- Rule category and stable identifier.
- Legal or contractual authority and source version.
- Exact geographic scope and direction where relevant.
- Vehicle, person, organisation and credential eligibility.
- Required evidence, enrolment and renewal state.
- Effective dates, time windows and conditional termination events.
- Calculation order, exclusions, verification state and last review.

Keep general toll abolition, territorial exemptions, professional reductions, temporary suspensions and payment-product discounts as separate rule types. Unknown eligibility must remain unknown. A credential or residence record alone does not establish entitlement. Consumers must read the canonical rule records rather than maintain independent copies of Portuguese legislation or tariff values.

This specification does not authorise provider integrations, personal-data processing, legal determinations or production implementation.