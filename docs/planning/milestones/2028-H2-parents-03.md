# CMR Detailed Milestones 28-23

This file contains 10 detailed tasks across 1 parent milestones. It is part of the [detailed milestone register](../../DETAILED_MILESTONE_REGISTER.md). The period index owns each parent title, target window and workstream. Common dependencies and approval gates are defined once in the register. Read only the required parent section.

## Parent 28-23

| ID | Task | Completion evidence |
|---|---|---|
| CMR-0541 | **Define supported journeys.** Specify road classes, modes, vehicle profiles, geography and route types for the this parent milestone | A test-case catalogue defines supported and explicitly unsupported journeys. |
| CMR-0542 | **Verify network prerequisites.** Check routable connectivity, direction, turn restrictions, access, levels and temporal validity for the this parent milestone | Network validation reports coverage and critical topology defects. |
| CMR-0543 | **Model legal constraints.** Map applicable tolls, vehicle restrictions, access windows and legal effective dates for the this parent milestone | Each rule has jurisdiction, source, effective interval and test cases. |
| CMR-0544 | **Prepare reference routes.** Create representative expected routes and edge cases for the this parent milestone | Reference cases include expected feasibility and documented reasoning. |
| CMR-0545 | **Prototype route calculation.** Run non-operational routing simulations for the this parent milestone on validated network subsets. | Simulation output is reproducible and includes route explanations. |
| CMR-0546 | **Implement approved routing.** Only after the relevant implementation gate, implement the bounded the this parent milestone routing capability. | The approved scope passes functional route feasibility tests. |
| CMR-0547 | **Test recovery and rerouting.** Test missed turns, closures, diversions, GPS loss, stale feeds and route oscillation for the this parent milestone | Each scenario has an expected recovery result and recorded test outcome. |
| CMR-0548 | **Test driver interaction.** Evaluate manoeuvre clarity, lane context, audio priority, parked mode and distraction limits for the this parent milestone | Usability and distraction reviews record findings and blocking defects. |
| CMR-0549 | **Run safety and legal review.** Review foreseeable misuse, false guidance, data uncertainty and applicable legal obligations for the this parent milestone | A documented review identifies residual risks and required mitigations. |
| CMR-0550 | **Gate operational exposure.** Assess monitoring, incident response, rollback, coverage limits and user-facing status for the this parent milestone | No live or public exposure proceeds without explicit recorded approval. |
