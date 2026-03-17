## ADDED Requirements

### Requirement: Presentation covers the defined agenda segments
The presentation SHALL include slides for each of the five agenda segments: Context & Goals, Technology Primer, Two Models (Homeowner-First vs Builder-First), PHB Perspective Open Discussion, and Wrap-Up.

#### Scenario: All agenda segments present
- **WHEN** the slide deck is opened
- **THEN** it SHALL contain clearly titled sections for each of the five agenda segments in order

---

### Requirement: Technology Primer defines key terms
The Technology Primer segment SHALL define each of the following terms before they are used in any subsequent slide: anchor administrator, Joint Fabric Datastore, JCM (Joint Commissioning Method), Administrator CAT (Case Admin Tag), and aggregator node.

#### Scenario: Term introduced before use
- **WHEN** a key term from the defined set appears in the Two Models or Open Discussion segment
- **THEN** that term SHALL have been defined in the Technology Primer segment that precedes it

---

### Requirement: Model comparison is presented without advocacy
The Two Models segment SHALL present the Homeowner-First and Builder-First models side by side using the comparison table from `e2e-joint-fabric-sync/proposal.md` without favoring or recommending either model.

#### Scenario: Comparison table reproduced accurately
- **WHEN** the Two Models slide is displayed
- **THEN** it SHALL include the dimensions: anchor at setup, transfer step required, remote consent gap, NOC root of trust, homeowner system provisioning, builder removal mechanism, datastore owner, Fabric Sync role, and long-lived entity holds CA

#### Scenario: No recommendation language present
- **WHEN** any slide in the Two Models segment is reviewed
- **THEN** it SHALL NOT contain language recommending, preferring, or concluding in favor of either model

---

### Requirement: Each open question occupies its own slide
The PHB Perspective Open Discussion segment SHALL present each of the five open questions from `e2e-joint-fabric-sync/proposal.md` on a dedicated slide to allow the facilitator to pace the discussion per question.

#### Scenario: Five open question slides present
- **WHEN** the Open Discussion segment is displayed
- **THEN** it SHALL contain exactly five slides, one per open question: (1) What is the builder's ecosystem? (2) Can the builder set up the homeowner's hub on-site — when does JCM happen? (3) Security primacy — homeowner as long-lived CA holder (4) Builder removal via Administrator CAT version rotation (5) Builder fleet management in Homeowner-First

---

### Requirement: Presentation follows the E2E meeting slide structure
The presentation SHALL follow the structural sequence established in the `E2E Meeting March 2 2026.pdf` template: (1) title slide with meeting name, date, and chair/co-chair names; (2) CSA Policy Reminders slide with standard boilerplate; (3) agenda slide; (4) content slides; (N) Questions slide. Each slide SHALL carry the standard E2E footer (`Matter E2E TT © 2023 Connectivity Standards Alliance`) and slide number.

#### Scenario: Title slide present with correct metadata
- **WHEN** the presentation is opened
- **THEN** the first slide SHALL display the meeting name, the session date, and the names of the chair and co-chair

#### Scenario: CSA Policy Reminders slide is second
- **WHEN** the presentation is opened
- **THEN** the second slide SHALL contain the full CSA Policy Reminders boilerplate covering Participation, Code of Conduct, Confidentiality, Recording, IPR, and Antitrust notices

#### Scenario: Questions slide is last
- **WHEN** the final slide is reached
- **THEN** it SHALL be a Questions slide consistent with the template

---

### Requirement: Presentation is self-contained and runnable via Slidev
The presentation SHALL be authored as a single `slides.md` file runnable with `npx slidev slides.md` without requiring additional configuration files or imported slide fragments.

#### Scenario: Presentation runs from a single command
- **WHEN** `npx slidev slides.md` is executed in the presentation directory
- **THEN** the presentation SHALL launch in a browser with all slides rendered and navigable

---

### Requirement: Presentation fits within 40 minutes
The slide count and content density SHALL be appropriate for delivery within the 40-minute session time budget, with each agenda segment sized to its allocated time slot.

#### Scenario: Segment timing is respected
- **WHEN** the facilitator advances through slides at a normal speaking pace
- **THEN** the deck SHALL be completable within 40 minutes with time allocations approximating: Context 5 min, Primer 7 min, Two Models 10 min, Open Discussion 15 min, Wrap-Up 3 min
