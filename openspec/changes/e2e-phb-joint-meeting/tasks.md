## 1. Project Setup

- [x] 1.1 Create `presentations/e2e-phb-joint-meeting/` directory
- [x] 1.2 Initialize `package.json` with Slidev as a dev dependency (`@slidev/cli`, `@slidev/theme-default`)
- [x] 1.3 Verify `npx slidev slides.md` runs successfully on an empty slide file

## 2. Boilerplate Slides

- [x] 2.1 Author title slide with meeting name ("E2E and PHB Tiger Team Joint Session"), date, Robert Farnum (Chair), and co-chair name
- [x] 2.2 Author CSA Policy Reminders slide reproducing the standard boilerplate verbatim (Participation, Code of Conduct, Confidentiality, Recording, IPR, Antitrust notices)
- [x] 2.3 Configure standard E2E footer (`Matter E2E TT © 2023 Connectivity Standards Alliance` + slide number) to appear on all content slides

## 3. Agenda Slide

- [x] 3.1 Author agenda slide listing the five session segments with time allocations (Context & Goals 0–5 min, Technology Primer 5–12 min, Two Models 12–22 min, PHB Perspective Open Discussion 22–37 min, Wrap-Up 37–40 min)

## 4. Content Slides — Context & Goals

- [x] 4.1 Author slide: PHB Ownership Transfer NFR — what is it and why does it matter?
- [x] 4.2 Author slide: What is `e2e-joint-fabric-sync` investigating? Scope and approach
- [x] 4.3 Author slide: Why a joint session? What each team brings (PHB = workflow knowledge, E2E = spec knowledge)

## 5. Content Slides — Technology Primer

- [x] 5.1 Author slide: Joint Fabric concepts — anchor administrator, Joint Fabric Datastore, JCM (Joint Commissioning Method)
- [x] 5.2 Author slide: Joint Fabric admin management — Administrator CAT (Case Admin Tag), CAT version rotation for admin removal
- [x] 5.3 Author slide: Fabric Synchronization concepts — aggregator node, bridged device access, cross-ecosystem commissioning

## 6. Content Slides — Two Models

- [x] 6.1 Author slide: Builder-First model overview — builder holds anchor at setup, transfers to homeowner via `TransferAnchorRequest`
- [x] 6.2 Author slide: Homeowner-First model overview — homeowner holds anchor from day one, builder joins as co-administrator
- [x] 6.3 Author slide(s): Side-by-side comparison table reproduced from `e2e-joint-fabric-sync/proposal.md` (split across two slides if too dense: builder-centric dimensions first, then homeowner-centric dimensions)

## 7. Content Slides — Open Discussion (5 Questions)

- [x] 7.1 Author slide: Q1 — What constitutes the builder's ecosystem? (hub, cloud platform, or mobile tool)
- [x] 7.2 Author slide: Q2 — Can the builder set up the homeowner's hub on-site? When does JCM happen relative to the job timeline?
- [x] 7.3 Author slide: Q3 — Security primacy: should the long-lived entity (homeowner) hold the root CA from day one?
- [x] 7.4 Author slide: Q4 — Builder removal via Administrator CAT version rotation: offline-node constraint and homeowner unilateral revocation
- [x] 7.5 Author slide: Q5 — Builder fleet management in Homeowner-First: N separate Joint Fabrics per property; is this operationally acceptable?

## 8. Closing Slide

- [x] 8.1 Author Questions slide consistent with the E2E meeting template

## 9. Validation

- [x] 9.1 Run `npx slidev slides.md` and verify all slides render and are navigable
- [x] 9.2 Verify slide count and content density can be walked through in ≤ 40 minutes
- [x] 9.3 Verify no recommendation or advocacy language appears in the Two Models segment
- [x] 9.4 Verify all five open question slides are present and each maps 1:1 to the questions in `e2e-joint-fabric-sync/proposal.md`
