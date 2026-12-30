# Passenger Ticket and Fare Product Wallet Specification

**Status: Concept-stage requirements.** This documentation preserves the approved concept scope. It does not authorise production integrations, background tracking, paid services or implementation.

This file owns the optional passenger wallet model for ticket supports, fare products, entitlement evidence and operator compatibility.

## 16. Transport pass and ticket wallet

The optional passenger wallet must model the support separately from the fare product. A support may be a physical smart card, app account, QR/barcode or paper ticket. A product may be a monthly pass, zone pass, prepaid balance, stored-value/zapping product, single/return/day ticket, subscription, reservation or supplement.

For every product, verify issuer, operator coverage, modes, zones, route restrictions, passenger category, validity dates, activation and validation rules, transfer conditions, balance/journey count where authorised, source and freshness. Compare the user's existing valid products against the full planned journey before recommending a purchase. Show uncovered segments and required supplements. Never assume that a card or pass works across operators merely because the same physical support can store multiple products.

Navegante is an initial example, not a universal model. Support other schemes such as Andante, CP cards and passes, and regional/island operator products through a flexible issuer/product model. Keep card ownership, discount eligibility and identity data minimal. Do not infer concession eligibility. Do not read, emulate, top up or validate physical cards without explicit technical authorisation and an approved integration. See `docs/ADDITIONAL_MOBILITY_SERVICES_SPECIFICATION.md`.
