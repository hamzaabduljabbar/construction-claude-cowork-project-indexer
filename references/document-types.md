# Construction Document Types Reference

What to extract from each document type when building the project context.

---

## Contract / Head Contract

**Identify by:** Title contains "Contract", "Agreement", "Deed". Parties section at the front. Schedule of contract particulars.

**Extract:**
- Contracting parties (full legal names, ABN)
- Contract sum and basis (lump sum / SOR / cost plus)
- Commencement and practical completion dates
- Milestone dates and liquidated damages for each
- LD rate per day or week
- Defects liability period
- Payment terms: claim dates, payment period, reference date
- Retention: rate and cap
- Security / bond: type, amount, form
- Key insurance requirements: type, amount, interested parties
- Any special conditions not in the standard form
- Pay-when-paid provisions (flag as HIGH RISK if found)
- Unlimited liability provisions (flag if found)
- Novation provisions
- Superintendent / client rep details

**Flag immediately:**
- Pay-when-paid or pay-if-paid clauses
- Liquidated damages above $X/day (set threshold in business context)
- Defects liability beyond 12 months
- Unlimited liability
- Unusual termination provisions

---

## Subcontract

**Extract same items as head contract plus:**
- Back-to-back provisions (does this flow down head contract terms?)
- Scope of works description
- Attendance items required from head contractor
- Interface responsibilities with other trades
- Programme obligations
- Specific technical requirements

---

## Specification

**Identify by:** Numbered sections by trade or work type. References to standards (AS, NZS). Technical language.

**Extract:**
- Project description and overall scope
- Trade sections present (list all)
- Referenced standards (AS codes)
- Quality and testing requirements
- Hold points and witness points
- Substitution rules (can you propose alternatives?)
- Specific client requirements (unusual finishes, sustainability targets)
- Any attendance or builder's work requirements between trades
- Commissioning and handover requirements

---

## Programme / Gantt Chart

**Identify by:** Bar chart format. Activities listed vertically. Timeline horizontally. Usually Excel, Microsoft Project, or PDF export.

**Extract:**
- Programme start date and planned completion date
- Total programme duration in weeks
- Critical path activities (those with zero float)
- Key milestones with dates
- Any float shown on non-critical activities
- External dependencies (council approvals, authority connections)
- Sequence of major trades

---

## Bill of Quantities / Schedule of Rates

**Identify by:** Tabular format. Item descriptions. Units. Quantities. Rate and total columns.

**Extract:**
- Trade sections and total values per section
- Contract total
- PC sums (provisional cost items)
- Provisional quantities (items where quantity may change)
- Items requiring tenderer to provide quantities
- Any notes or qualifications in the BOQ

---

## Scope of Works Letter / Invitation to Tender

**Identify by:** Letter format from client. Describes what is to be priced. Lists inclusions and exclusions.

**Extract:**
- What is explicitly included
- What is explicitly excluded
- Interface responsibilities with other contractors
- Any contractor-designed elements
- Specific client requirements not in the drawings or spec
- Tender return date and format

---

## RFI Register

**Identify by:** Table with RFI numbers, questions, dates, responses.

**Extract:**
- Total RFIs open and closed
- Any RFIs that changed scope or design (flag for variation register)
- Outstanding RFIs that have not been responded to

---

## Variation Register

**Identify by:** Table with variation numbers, descriptions, claimed amounts, approved amounts, status.

**Extract:**
- Total variations claimed vs approved
- Any disputed variations (flag for review)
- Variations pending client approval

---

## Meeting Minutes

**Identify by:** Date, attendees list, numbered agenda items, action items with owners and due dates.

**Extract:**
- Key decisions made
- Action items with owner and due date
- Any items that affect scope, programme, or contract

---

## Insurance Certificate

**Identify by:** Insurance company letterhead. Policy number. Insured party. Coverage amounts.

**Extract:**
- Insured party name
- Policy types and coverage amounts
- Expiry date
- Any notable exclusions

---

## Subcontractor Quote / Tender

**Identify by:** Company letterhead. Scope description. Price breakdown. Inclusions/exclusions.

**Extract:**
- Quoted amount
- Scope included (match to your requirements)
- Specific exclusions (note any that create a gap)
- Qualifications or assumptions
- Quote validity period
- Programme assumptions
