# Construction Drawing Types Reference

Used by the project indexer (Phase 3) and `process_drawings.py` to classify each drawing sheet.

---

## Classification guide

Classify each sheet into one primary type. Use sheet number prefix, title block, and content to determine type.

| Prefix | Type | Typical content |
|---|---|---|
| A-, AR- | Architectural | Floor plans, elevations, sections, details, finishes schedules |
| S-, ST-, STR- | Structural | Footing plans, framing plans, connection details, reinforcement schedules |
| C-, CV-, CIVIL- | Civil / Site | Site plans, earthworks, drainage, roads, retaining walls |
| M-, MEC-, MECH- | Mechanical / HVAC | Ductwork plans, plant room layouts, equipment schedules |
| E-, EL-, ELEC- | Electrical | Power plans, lighting plans, switchboard schedules, cable routes |
| P-, PL-, PLMB- | Plumbing / Hydraulic | Pipe layouts, fixture schedules, drainage plans, hot water |
| FP-, FPR- | Fire protection | Sprinkler plans, hose reel locations, FIP locations |
| L-, LA-, LAND- | Landscape | Site boundaries, planting plans, hard landscape, levels |
| IN-, INT- | Interiors | Reflected ceiling plans, joinery details, finishes schedules |
| SK- | Sketch / Design intent | Informal sketches, concept diagrams — low precision flag |

---

## What to extract per type

### Architectural
- Total floor area per level (m²)
- Number of levels
- Room names and areas from schedule
- Door and window schedule (if present)
- Finishes schedule (if present)
- North point and scale

### Structural
- Foundation type (pad, strip, raft, piles)
- Number of footings / piles
- Structural system (steel frame, concrete, timber)
- Key member sizes from schedule
- Connection types noted
- Design loads noted

### Civil / Site
- Site area
- Cut and fill volumes (if noted)
- Drainage invert levels
- Road or pavement areas
- Services locations (existing and proposed)

### Mechanical / HVAC
- System type (ducted, VRV, chilled water)
- Plant locations
- Equipment schedule items

### Electrical
- Supply voltage and capacity
- Main switchboard location
- Number of sub-boards
- Generator / UPS provisions

### Plumbing
- Hot water system type and location
- Number of fixtures by type
- Grease trap provisions

---

## Scanned drawing flags

If a sheet is scanned (no text layer), flag it as:

```
[SCANNED DRAWING — image only. Quantities from this sheet are LOW CONFIDENCE. Visual inspection only.]
```

Do not attempt quantity takeoff from scanned sheets without manual verification.

---

## Cross-reference rules

When a drawing references another sheet, record both directions:
- Sheet A references Sheet B → note in Sheet A entry AND Sheet B entry
- Common cross-references: structural details to general arrangement, architectural sections to elevations, services to architectural

---

## Symbol library extraction

From each legend block, extract:
- Symbol image description (text only — describe what the symbol represents)
- Symbol meaning / abbreviation
- Which drawing discipline this applies to

Compile into a single symbol library in `drawings.md` rather than repeating per sheet.
