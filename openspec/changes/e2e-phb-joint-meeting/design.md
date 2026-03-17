## Context

The deliverable is a Slidev presentation to be delivered live in a 40-minute collaborative session between the E2E and PHB Tiger Teams. The session is the first of a series aimed at building shared understanding — not making decisions — around the PHB Ownership Transfer NFR and the `e2e-joint-fabric-sync` proposal.

The presentation must work as a live presentation tool (speaker-navigable, self-contained) and be readable as a standalone document if shared afterward.

## Goals / Non-Goals

**Goals:**
- Produce a Slidev deck that covers the five agenda segments (Context & Goals, Technology Primer, Two Models, Open Discussion, Wrap-Up) within 40 minutes
- Make the content understandable to a PHB audience that may not have deep Matter multi-admin background
- Surface the open questions from `e2e-joint-fabric-sync` cleanly so the discussion segment is focused and productive
- Keep slides minimal — support the speaker, not replace them

**Non-Goals:**
- Not a decision document — no recommendations or conclusions for either model
- Not a tutorial — technology primer covers only what is directly relevant to ownership transfer
- No GitHub hosting, README, or contributor instructions at this time

## Decisions

**Slidev with default theme**
Slidev's markdown-driven authoring keeps the deck version-controlled alongside the proposal. The default theme is sufficient; no custom theming needed for an internal session.

**One file: `slides.md`**
All slides in a single `slides.md` at the root of the presentation directory. No multi-file imports — keeps it simple to run and share.

**Slide structure follows the `E2E Meeting March 2 2026.pdf` template**
The March 2 2026 E2E meeting PDF establishes the canonical slide structure for E2E/CSA meetings. The new deck SHALL follow the same structural sequence:
1. Title slide — meeting name, date (March [TBD] 2026), chair and co-chair names
2. CSA Policy Reminders — reproduced verbatim from the standard boilerplate (Participation, Code of Conduct, Confidentiality, Recording, IPR, Antitrust)
3. Agenda slide — bullet list of session topics with time allocations
4–N. Content slides — one section per agenda segment
Last. Questions slide

Each content slide carries the standard E2E footer: `Matter E2E TT © 2023 Connectivity Standards Alliance` and slide number.

**Agenda content maps to the e2e-joint-fabric-sync proposal**
Content slides follow the five-segment agenda from the proposal (Context & Goals, Technology Primer, Two Models, Open Discussion, Wrap-Up). The Homeowner-First vs Builder-First comparison table is reproduced directly. Each of the five open questions gets its own slide.

**No presenter notes required for first draft**
Notes can be added later. First draft focuses on slide content only.

## Risks / Trade-offs

- **PHB audience unfamiliarity with JF/FabSync terminology** → Mitigation: Technology Primer segment introduces key terms (anchor, JCM, CAT, datastore, aggregator) with one-line definitions before any model comparison
- **40 minutes is tight if discussion runs long** → Mitigation: Wrap-Up segment is explicitly timeboxed to 3 minutes; facilitator should watch the clock at the 22-minute mark entering the Open Discussion segment
- **Comparison table may be too dense for a slide** → Mitigation: Split into two slides if needed — one for builder-centric dimensions (setup, transfer, fleet), one for homeowner-centric dimensions (CA ownership, removal, Fabric Sync role)
