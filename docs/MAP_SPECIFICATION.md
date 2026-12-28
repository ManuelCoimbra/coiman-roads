# CMR Maps — Map Specification

**Status: Future product specification. Map implementation is not authorised by this document.**

## Implementation gate
Do not begin map implementation or port the existing Portugal map until the project owner explicitly authorises the work and approves the source map, data strategy and scope.

## Road geometry
Represent individual carriageways where physically separate, directional roads, ramps, slip roads, roundabouts, service roads and connectors. Preserve correct topology and direction. Represent bridges, viaducts, tunnels, underpasses and elevated sections. Record elevation and vertical relationships where relevant.

## Lane geometry
Where reliable evidence exists, model lane count, direction, lane destinations, mandatory turns, restrictions, merging and diverging lanes, lane transitions and road markings. Do not infer lane geometry from weak evidence. Record unknowns explicitly.

## Junctions
Represent actual connections between road segments. Distinguish grade-separated crossings from at-grade intersections. A visual crossing does not imply a connection. Complex multi-level junctions require human review.

## 3D infrastructure
Potential features include individual bridge decks, viaducts, tunnel portals, underpasses, retaining structures, terrain and relevant buildings or landmarks. Models must align with geographic coordinates, elevation and road connectivity. A visually accurate model connected to the wrong carriageway is invalid.

## Roadside information
Signs and markings should support geographic position, orientation, direction of travel, applicable road segment and the manoeuvre or destination they describe. Include advance direction signs, exit panels, chevrons, speed limits, distance markers and lane-specific information where documented.

## Quality and scope
Every feature should retain source, licence, source date, last verification date, confidence, validation history, reviewer status and known limitations. Complex junctions, bridges, tunnels and lane configurations require human review.

The first coverage target is mainland Portugal, the Azores and Madeira including Porto Santo. Municipality and parish coverage should be planned using suitable licensed administrative data. High-detail mapping comparable to leading consumer map platforms is a long-term ambition, not a delivery commitment.
