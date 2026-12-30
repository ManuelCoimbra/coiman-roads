# Vehicle Profiles and Efficiency Specification

**Status: Concept-stage requirements.** This documentation preserves the approved concept scope. It does not authorise production integrations, background tracking, paid services or implementation.

This file owns vehicle profiles, vehicle-specific efficiency, segment-level speed and efficiency learning, speed-limit awareness and the privacy controls for these driving data.

## 4. Vehicle profiles

Allow users to create one or more vehicle profiles. The profile should include:
- Manufacturer, model, model year and generation.
- Exact trim and engine/motor variant where known.
- Fuel or energy type, transmission and drivetrain where relevant.
- Official or user-entered consumption/efficiency figures.
- Tank or usable battery capacity when relevant.
- Optional vehicle class for toll calculation, including height/axle/category requirements where applicable.
- Optional user-specific efficiency calibration.

Do not require a VIN. Do not infer an exact engine or trim from model and year alone. Ask the user to confirm ambiguous variants. Store only information needed for estimates.

For combustion vehicles, estimate fuel use by road segment and speed profile, considering vehicle-specific efficiency curves where reliable data exists, road type, gradient, traffic, stop/start behaviour, load and weather only where supported. For electric vehicles, estimate energy use with speed, gradient, temperature and vehicle-specific efficiency where reliable data exists.

A vehicle profile must distinguish manufacturer figures, independent test data, modelled estimates and the user's measured consumption. Allow calibration from voluntary fuel purchases, charging sessions or trip totals. Do not claim precise vehicle physics when only generic data is available.

## 5. Segment-level speed and efficiency profile

With explicit opt-in, CMR may learn the user's typical speed and energy/fuel consumption on different road segments or road classes. The purpose is to improve ETA and cost estimates, not to encourage speeding.

Requirements:
- Use legally compliant speed limits and vehicle restrictions as hard constraints.
- Record speed distributions by segment and time context only when necessary and consented.
- Distinguish free-flow observed speed from congestion and from the legal speed limit.
- Do not use a user's historical speeding behaviour as a recommended target.
- Explain that vehicle consumption often changes with speed and driving conditions, using calibrated estimates rather than universal claims.
- Offer an efficient-speed suggestion only when it remains within the legal limit and safe conditions.
- Compare the estimated time and fuel/energy cost of legal alternatives.
- Provide controls to inspect, pause, reset and delete learned profiles.
- Prefer on-device aggregation and short retention of raw location/speed traces.

## 6. Speed-limit and enforcement awareness

CMR may provide safety-oriented speed information:
- Posted speed limits and their effective location/direction.
- Temporary speed restrictions and variable limits.
- Fixed speed cameras and average-speed enforcement sections where publication and reuse are lawful.
- School zones, roadworks, dangerous bends and other context-specific restrictions where reliable.
- A current-speed display and configurable overspeed warning.
- Average-speed monitoring over the full enforcement section.

For average-speed sections, calculate the vehicle's elapsed time and average speed across the complete section, accounting for the legally applicable limit and any known limit changes. Warn early if current driving makes it likely that the average will exceed the limit. The advice must be to reduce speed safely and remain within the applicable limit for the rest of the section.

Never recommend briefly slowing down to manipulate an average-speed measurement, then accelerating above the limit. Never provide tactics for evading, defeating or exploiting enforcement systems. Do not imply that a short speed reduction erases earlier speeding. If the section's legal limit or measurement boundaries are uncertain, do not calculate a definitive enforcement result.

Fixed and average-speed camera records must be sourced, dated, direction-specific and verified. Do not imply that a camera is active unless this is confirmed. Mobile camera reports are temporary, uncertain user reports unless confirmed by an authorised source. Their presentation must comply with local law and must never encourage speeding between enforcement points.

## 10. Consent and privacy

Vehicle profiles are optional. Learned driving patterns, speed histories, travel routines and location traces require clear purpose and appropriate consent.

- Manual vehicle entry must work without location tracking.
- Learning segment-level speed/efficiency profiles must be separately opt-in.
- Explain exactly which location, speed and vehicle data is collected and why.
- Prefer on-device processing and aggregated segment statistics.
- Do not retain continuous raw traces longer than necessary.
- Provide review, pause, reset, export and deletion controls.
- Do not expose individual driving profiles to other users.
- Do not sell driving or journey profiles or use them for advertising.
- Complete GDPR/privacy impact assessment before background collection.
- Do not use personal driving data to train models unless separately and explicitly authorised with a lawful basis.
