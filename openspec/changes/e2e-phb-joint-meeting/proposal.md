## Why

The PHB Tiger Team has an open Ownership Transfer NFR and the E2E team has formulated the `e2e-joint-fabric-sync` proposal investigating how Joint Fabric and Fabric Synchronization apply to it. Neither team has full visibility into the problem alone — PHB understands the builder and homeowner workflows; E2E understands the Matter specifications. This is the first in a series of collaborative sessions to build shared understanding of the use case before converging on a solution.

## What Changes

Kick off the first collaborative session between E2E and PHB, structured around the `e2e-joint-fabric-sync` proposal. The goal is shared understanding — not decisions.

### Agenda (40 min)

| Time | Topic |
|------|-------|
| 0–5 min | **Context & Goals** — What is the PHB Ownership Transfer NFR? What is `e2e-joint-fabric-sync` trying to understand? Why a joint session? |
| 5–12 min | **Technology Primer** — Brief walkthrough of Joint Fabric (anchor, datastore, JCM, CAT-based admin removal) and Fabric Synchronization (aggregator, bridged access, cross-ecosystem commissioning) as they relate to ownership transfer |
| 12–22 min | **System Lifecycle: Installation & Ongoing Operations** — Present the two phases: Builder/Contractor Installation Phase (Builder-First) and Homeowner Post-Occupancy Phase (warranty, addons, maintenance); explore how Joint Fabric supports both phases with different administrative patterns |
| 22–37 min | **PHB Perspective: Open Discussion** — E2E surfaces the open questions it cannot answer alone; PHB shares their builder workflow, ecosystem model, and operational constraints; both teams build shared context together |
| 37–40 min | **Wrap-Up** — What did we learn? What do we need to explore next? Agree on follow-up sessions or async next steps |

- Deliver a Slidev presentation during the session covering the agenda above

## Capabilities

### New Capabilities
- `meeting-presentation`: Slidev presentation covering the `e2e-joint-fabric-sync` proposal and PHB Ownership Transfer NFR administrative role scenarios, delivered live during the joint session

### Modified Capabilities
<!-- No existing capabilities are being modified -->

## Impact

**Primary Reference:**
- `openspec/changes/e2e-joint-fabric-sync/proposal.md` — the change being presented and discussed

**Stakeholders:**
- PHB Tiger Team
- E2E Tiger Team

**New Dependencies:**
- Slidev (npm package) to author and render the presentation
- Node.js tooling for local development

**Project Structure:**
- New presentation directory with Slidev deck and assets
