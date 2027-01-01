# Portugal Transport and Public Services

## 15. Data-provider correspondence and permission workflow

Written communication with public authorities, operators, municipalities, data publishers and rights holders is an approved part of the long-term CMR research plan. It can begin well before implementation. Early clarification is useful because legal review, data-sharing agreements, procurement, technical onboarding and approval processes may take months.

### 15.1 When to contact a provider

Contact should follow a documented source assessment. A request is justified when:
- A dataset appears essential but has no explicit reuse licence.
- A public map or directory exists, but machine-readable access or bulk export is unclear.
- Data is available commercially and a project-specific licence or non-commercial arrangement may be possible.
- A source needs clarification about update frequency, coverage, accuracy, attribution or permitted caching.
- An authoritative dataset is incomplete, stale or missing a region.
- A future production integration will require an API key, technical agreement, feed subscription or data-sharing agreement.

Do not contact providers merely to ask for information already clearly documented. Do not request personal data, protected records or sensitive infrastructure details.

### 15.2 Contact register

Maintain a correspondence register in project documentation or a dedicated tracked file. Each entry should include:
- Provider and responsible department.
- Dataset, service or subject.
- Reason for contact and evidence of the gap.
- Exact questions to resolve.
- Requested format and geographic coverage.
- Intended CMR use, including display, caching, transformation and redistribution.
- Expected update frequency and service expectations, if relevant.
- Licence, attribution, fees, restrictions and required agreements.
- Contact channel and official contact details.
- Draft status, owner approval, sent date and sender.
- Provider response date, reference number and named contact where appropriate.
- Outcome, conditions, expiry/review date and linked evidence.
- Follow-up date and responsible person.

Never record credentials, private personal data or unnecessary personal contact details in the public repository. Keep confidential correspondence and agreements in an appropriately restricted location. Public documentation should record only the decision, conditions and non-confidential references.

### 15.3 Drafting and approval process

1. Research identifies a specific data gap and records source evidence.
2. Prepare a concise, provider-specific message in the appropriate language.
3. Explain that CMR is a developing, non-commercial project if that remains accurate at the time of contact. Do not promise future commercial terms or imply official endorsement.
4. Ask separately about access, technical format, update frequency, licence, attribution, caching, transformation, public display, redistribution and fees.
5. Include only the minimum project description needed.
6. Present the draft to the project owner for review.
7. The project owner sends the message or explicitly authorises another sender. No message is sent automatically.
8. Record the sent date and response, then translate the response into explicit source-use conditions.
9. Do not ingest or publish restricted data until permission or licence is documented and approved.
10. Recheck permissions before material changes in use, redistribution, commercial status or data processing.

### 15.4 Contact priority

Prioritise requests by dependency and lead time.

- Priority A, foundational: national address/building data, administrative and transport networks, essential facility directories, official live transport/disruption feeds and core mapping licences.
- Priority B, high-value coverage: public amenities, libraries, healthcare, education, emergency facilities, ports, trails, environmental hazards and island-specific datasets.
- Priority C, enrichment: detailed opening hours, facilities, historical archives, specialist local records, imagery, cultural content and optional commercial services.

### 15.5 Current correspondence candidates

These are research candidates, not messages already sent.

| Provider | Subject | Reason to contact | Trigger |
|---|---|---|---|
| CTT | Letter-box and postal-establishment bulk data | Confirm machine-readable access, update frequency and reuse conditions | After current public listing and terms are inspected |
| INE | CE-SIG underlying facility datasets | Confirm export/API, source licences, coverage and refresh | After CE-SIG technical testing |
| DGLAB | RNBP branch and mobile-library records | Confirm current complete list, coordinates, mobile routes/stops and reuse | After published lists are compared |
| Turismo de Portugal | SIGTUR walking/cycling and marina layers | Confirm licences, completeness, update cadence and redistribution | After schema and coverage inspection |
| PSP / DGPJ | Public directory and justice-map data | Confirm bulk export/API and reuse conditions | After export options are tested |
| Municipalities | Public toilets, fountains, Wi-Fi, sport, recreation and street amenities | Fill verified local coverage gaps | After municipal source audit |
| APA / ERSAR / regional authorities | Water, wastewater, waste and bathing-water data | Resolve licence, freshness and island gaps | Only for datasets retained after technical review |
| IPMA | Weather and warning API | Confirm intended-use requirements, attribution and production access | Before integration planning or use beyond permitted testing |
| ANACOM / telecom operators | Connectivity coverage | Clarify resolution, methods and redistribution | After resource-level licence review |

The project owner has stated that they are willing to write to providers when the relevant stage is reached. Prepare the correspondence plan and drafts in advance, then present them for owner review. The project owner sends the approved message unless they explicitly authorise another sender. No message is sent automatically. The development timeline is not a reason to postpone identifying permission dependencies.

### 15.6 Approval and status vocabulary

Use these statuses only for the provider-correspondence workflow. They do not replace the readiness states in [section 5 of the source register](source-register-and-coverage.md#5-geographic-completeness-matrix):
- research-needed
- technical-test
- draft-needed
- draft-ready
- owner-review
- approved-to-send
- sent
- awaiting-response
- clarification-needed
- permission-granted
- permission-denied
- restricted-use
- no-response
- closed

Approved-to-send means the owner authorised sending that specific message. It does not authorise data ingestion, publication or production integration. Permission-granted must link to the actual written permission or licence and its conditions.

