# Journey Costs, Vehicle Profiles and Travel Alerts

**Status: Concept-stage requirements.** This documentation preserves the approved concept scope. It does not authorise production integrations, background tracking, paid services or implementation.

This file is the navigation index for journey-cost and travel-alert requirements. Load only the domain specification needed for the task. Original section numbers are retained in child documents for traceability.

## Canonical document ownership

| Area | Canonical specification |
|---|---|
| Shared cost engine, fare and tariff provenance, multimodal comparison, multi-stop costing | [Journey Cost Engine](JOURNEY_COST_ENGINE_SPECIFICATION.md) |
| Vehicle profiles, efficiency, speed awareness and driving-data privacy | [Vehicle Profiles and Efficiency](VEHICLE_PROFILES_AND_EFFICIENCY_SPECIFICATION.md) |
| Road and transport alerts, user reports and moderation | [Road Alerts and User Reports](ROAD_ALERTS_AND_USER_REPORTS_SPECIFICATION.md) |
| Fuel stations, fuel products and pump-level data | [Fuel Station and Pump Data](FUEL_STATION_AND_PUMP_DATA_SPECIFICATION.md) |
| Passenger ticket supports, fare products and wallet | [Passenger Ticket Wallet](PASSENGER_TICKET_WALLET_SPECIFICATION.md) |
| Toll calculation, payment compatibility and vehicle access | [Toll and Vehicle Access Costing](TOLL_AND_VEHICLE_ACCESS_COSTING_SPECIFICATION.md) |
| Flight fares and aviation journey costs | [Aviation Journey Costs](AVIATION_JOURNEY_COSTS_SPECIFICATION.md) |

## Shared dependencies

All child specifications inherit the source-rights, provenance, privacy, safety and approval requirements in [Data Standards](DATA_STANDARDS.md), [CMR Data Foundation](CMR_DATA_FOUNDATION_SPECIFICATION.md), [Security and Privacy](SECURITY_PRIVACY_AND_ACCOUNT_GOVERNANCE_SPECIFICATION.md) and [Routing and Journey Engine](ROUTING_AND_JOURNEY_ENGINE_SPECIFICATION.md).

The [Portugal legal and toll inventory](data/portugal/legal-tolls-and-audio.md#23-portuguese-toll-exemptions-reductions-and-temporary-suspensions) owns Portuguese toll legislation and source evidence. The [Mobility domain index](domains/mobility/README.md) owns the broader mobility capability map.
