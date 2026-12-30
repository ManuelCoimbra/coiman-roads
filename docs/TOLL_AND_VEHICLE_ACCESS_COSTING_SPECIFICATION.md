# Toll and Vehicle Access Costing Specification

**Status: Concept-stage requirements.** This documentation preserves the approved concept scope. It does not authorise production integrations, background tracking, paid services or implementation.

This file owns toll-cost application, payment-product compatibility and vehicle-access credential requirements. Portuguese legal source evidence is maintained in the Portugal inventory.

## 17. Toll, payment and vehicle-access compatibility

Journey costing and vehicle routing must consume the credential and permit records defined in [Mobility Accounts, Credentials and Permits](domains/mobility/mobility-04-37-mobility-accounts-credentials-permits-and-vehicle-ac.md#37-mobility-accounts-credentials-permits-and-vehicle-access).

For toll estimates, distinguish:
- Via Verde electronic toll identifiers and the services included in the user's current subscription.
- ViaCard prepaid discounts for the Lusoponte 25 de Abril and Vasco da Gama bridges. ViaCard is separate from Via Verde and does not provide general motorway toll interoperability.
- CTT prepaid Via Verde identifiers and their toll-only service scope.
- TollCard and EasyToll products for eligible foreign-registered vehicles, including their activation, fees, validity and Lusoponte exclusions.
- Via Verde visitor products and recognised interoperable/EETS devices.

Check the user's actual product, vehicle registration, vehicle class, road operator, bridge concession, country and eligible lane before treating a toll as covered. Show separately the gross toll, discount, account debit, administrative fee and any subscription cost when reliable tariffs exist. Do not assume a Via Verde identifier covers ViaCard discounts or vice versa.

For vehicle routing, check applicable low-emission zones, restricted urban areas, resident/company/visitor access permits, parking entitlements, loading permissions and professional vehicle authorisations. Use the exact vehicle emissions class and legal vehicle category. Do not infer Euro class from fuel type or registration year when an authoritative record is available or required.

Keep permit compatibility separate from route geometry and parking availability. A valid parking permit does not prove a space is available. A controlled-area access permit does not necessarily grant parking. Unknown credential status must be shown as unknown, never as permission.

See [Mobility Accounts, Credentials and Permits](domains/mobility/mobility-04-37-mobility-accounts-credentials-permits-and-vehicle-ac.md#37-mobility-accounts-credentials-permits-and-vehicle-access) and docs/PARKING_SPECIFICATION.md.

## 21. Portugal toll benefits and legal rule consumption

The authoritative Portuguese legal source register is [section 23, Portuguese Toll Rules](data/portugal/legal-tolls-and-audio.md#23-portuguese-toll-exemptions-reductions-and-temporary-suspensions). It owns the legislation, exact affected road sections, eligibility conditions, effective dates, conditional expiry events and source references. Update legal evidence there after verifying the current published law and official provider terms. Do not duplicate statutory summaries or tariff values in this specification.

The Journey Costs engine consumes the versioned legal rules and calculates their effect on a complete journey. For each affected segment, retain the rule identifier and version, travel date and time, segment geometry, direction, vehicle class, user or organisation eligibility, credential and enrolment state, required evidence, standard tariff, benefit calculation, residual charge, fees and verification status.

Support distinct rule families for general toll abolition, territorial residence or registered-office exemptions, professional transport reductions, temporary vehicle-category suspensions, vehicle-class discounts and payment-product or crossing-frequency discounts. Apply rules only to eligible segments and periods, in the legally prescribed order. Do not stack benefits unless the source law or concession terms explicitly allow it.

If eligibility or evidence is unknown, mark the benefit as unverified and retain the standard-cost scenario. Show the normal tariff, applicable benefit and final estimated charge separately. Preserve historical rule versions so saved journey estimates can be reproduced for their original travel dates.

The Routing and Journey Engine must consume the same canonical rule records before route scoring. This specification owns journey-cost calculation and presentation, not the underlying legal source register.
