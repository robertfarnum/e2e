## Context

The PHB Tiger Team's Ownership Transfer NFR describes a lifecycle where a builder or installer commissions
and configures Matter devices in a property, then hands off ownership and control to a homeowner. The
handoff must be:

- **Complete**: homeowner gains full administrative control
- **Exclusive or additive**: builder access is either removed or scoped as desired
- **Non-disruptive**: devices do not need to be re-commissioned
- **Standards-based**: achievable via Matter specification mechanisms

Two Matter technologies are candidates: **Joint Fabric** and **Fabric Synchronization**. These are not
competing solutions — they operate at different layers of the ownership and access problem.

Reference specifications:
- `multi_admin/multi_admin.adoc` — Joint Fabric architecture, JCM, Anchor Administrator selection, `TransferAnchor`
- `multi_admin/fabric_synchronization.adoc` — Fabric Sync setup, aggregator, bridged nodes, user consent
- `service_device_management/JointFabricAdministratorCluster.adoc` — `TransferAnchorRequest/Complete`, `ICACCSRRequest`
- `service_device_management/JointFabricDatastoreCluster.adoc` — shared datastore, node/group/ACL management

## Goals / Non-Goals

**Goals:**
- Decompose the PHB Ownership Transfer NFR into discrete, technology-assessable requirements
- Identify which requirements Joint Fabric satisfies, which Fabric Synchronization satisfies, and which require both
- Identify requirements that neither technology currently satisfies (gaps)
- Produce a capability-to-requirement applicability map suitable for PHB Tiger Team review

**Non-Goals:**
- Implement any new E2E tests (analysis only)
- Modify existing Matter specifications
- Design builder or homeowner application UX
- Address NFRs other than Ownership Transfer

## Decisions

### Decision 1: Frame the NFR as three distinct sub-problems

The Ownership Transfer NFR decomposes into three problems that technologies address independently:

| Sub-problem | Description |
|---|---|
| **A. CA / Identity Transfer** | Who holds Certificate Authority control and can issue/revoke NOCs? |
| **B. Device Access Transfer** | Who can control and administer devices after handoff? |
| **C. Cross-Ecosystem Access** | Can builder and homeowner ecosystems co-exist with scoped access? |

*Rationale*: Conflating these leads to selecting a single technology when a combination is actually required.
Joint Fabric addresses A and B. Fabric Synchronization addresses C. The critical open question is *which entity holds the Anchor CA* — this determines which design option applies.

### Decision 2: Two candidate design options — Builder-First and Homeowner-First

The choice of initial Anchor Administrator defines two fundamentally different workflows. This decision is **unresolved** and requires PHB Tiger Team input on builder operational model and security policy.

#### Option A: Builder-First (Anchor transfers at handoff)

```
Phase 1 — Builder sets up Joint Fabric (builder = Anchor ★)
  Builder Ecosystem [Anchor ★] [Datastore]
       │ commissions
       ▼
  [D1] [D2] [D3]

Phase 2 — Homeowner joins via JCM as co-Admin
  Builder [Anchor ★] ──cross-signs ICAC──▶ Homeowner [Admin]

Phase 3 — Anchor transfers at handoff
  Homeowner sends TransferAnchorRequest ──▶ Builder [Anchor ★]
  Builder freezes Datastore, homeowner copies it, becomes Anchor ★
  Builder Administrator CAT version incremented → access revoked

Phase 4 — Post-handoff
  Homeowner [Anchor ★] [Datastore]
  Builder access: removed (or scoped via Fabric Sync)
```

**Advantages**: Builder workflow is independent upfront; homeowner system need not exist at job start.
**Disadvantages**: `TransferAnchorRequest` requires co-located or asynchronous mutual consent; offline nodes at transfer time can block the procedure; homeowner only gains CA authority at the end.

#### Option B: Homeowner-First (Anchor with homeowner from day one)

```
Phase 1 — Homeowner ecosystem stands up Joint Fabric (homeowner = Anchor ★)
  Homeowner Ecosystem [Anchor ★] [Datastore]

Phase 2 — Builder joins via JCM as scoped co-Admin
  Homeowner [Anchor ★] ──cross-signs ICAC──▶ Builder [Admin]

Phase 3 — Builder commissions devices onto homeowner's Joint Fabric
  Builder [Admin] commissions [D1] [D2] [D3]
  NOCs chain to homeowner RCAC from first commissioning

Phase 4 — Builder removal at handoff (no TransferAnchor needed)
  Homeowner [Anchor ★] increments Administrator CAT version
  Issues updated NOCs to remaining admins; builder access revoked
```

**Advantages**: Homeowner holds CA authority from day one; no `TransferAnchorRequest` required; remote-consent gap eliminated; homeowner can revoke builder access unilaterally at any time.
**Disadvantages**: Homeowner ecosystem must exist before builder commissions devices; builder fleet management requires maintaining N separate co-admin relationships (one per property); JCM setup must occur before device commissioning begins.

#### Comparison

| Dimension | Builder-First (Option A) | Homeowner-First (Option B) |
|---|---|---|
| Anchor at setup | Builder | Homeowner |
| `TransferAnchorRequest` needed | Yes | No |
| Remote consent gap | Yes | Eliminated |
| Homeowner CA authority | Gained at transfer | From day one |
| Device NOC root of trust | Builder RCAC → transferred | Homeowner RCAC always |
| Builder removal mechanism | CAT version rotation post-transfer | CAT version rotation (unilateral) |
| Homeowner system prerequisite | Not required upfront | Required before commissioning |
| Builder fleet complexity | Lower (one builder fabric) | Higher (N per-property co-admin) |
| Security primacy (homeowner outlasts builder) | Partial | Full |

### Decision 3: Security primacy favors Homeowner-First

The homeowner is the permanent, long-lived occupant of the property. The builder is a transient participant. The principle that the durable entity should hold root certificate authority — rather than receive it via transfer — directly favors Option B. Builder fleet management complexity (managing N per-property JCM relationships with distinct cross-signed ICACs) must give way to home ownership of the certificate chain.

*This is a recommended direction, not a final decision.* PHB Tiger Team must confirm given their understanding of builder operational constraints that E2E does not have visibility into.

### Decision 4: Builder removal via Administrator CAT version rotation (both options)

Regardless of which design option is selected, builder access revocation uses the same mechanism: the Anchor Administrator (homeowner in Option B, or homeowner post-transfer in Option A) increments the Administrator CAT version, issues updated NOCs to all administrators that should retain access, and updates ACL entries across all nodes. The builder's administrator, which does not receive a NOC with the new CAT version, loses `Administer` privilege network-wide.

*Constraint*: All nodes must be reachable at time of revocation. Offline nodes retain the old ACL entry until they reconnect and receive the updated configuration from the Datastore. This constraint applies equally in both options.

### Decision 5: Fabric Synchronization role depends on option chosen

- **Option A (Builder-First)**: Fabric Sync plays a central bridging role when the builder has devices on a private fabric that cannot be transferred via Joint Fabric. It also provides the post-handoff co-access channel if builder warranty or monitoring access is retained.
- **Option B (Homeowner-First)**: Fabric Sync's role is reduced. Since all commissioned devices go directly onto the homeowner's Joint Fabric, no private-fabric bridging gap exists. Fabric Sync is applicable only if the builder needs scoped post-handoff monitoring access via a separate bridged channel.

### Decision 6: Gap areas requiring PHB input

| Gap | Applies To |
|---|---|
| **Builder ecosystem definition** — Is it a per-job-site device, a cloud fleet platform, or a mobile tool? This determines JCM feasibility and timing. | Both options |
| **JCM timing** — Can the builder provision the homeowner's ecosystem on-site at job start? Must JCM occur before the job? Can it be pre-authorized out-of-band? | Option B primarily |
| **Joint Fabric provisional status** — Specification marks both Joint Fabric and JCM as provisional. PHB timeline must be validated against ratification schedule. | Both options |
| **Offline node revocation** — No mechanism to force-revoke access to offline nodes at time of CAT rotation. Nodes get updated when they reconnect via Datastore subscription. | Both options |
| **TransferAnchorRequest offline node blocking** — A non-clean Datastore state (any `Pending`/`DeletePending` entries) blocks the transfer until resolved. | Option A only |

## Risks / Trade-offs

- **Builder workflow unknown to E2E** → PHB Tiger Team owns the answer to what the builder's ecosystem is and how JCM setup fits into construction timelines. E2E cannot resolve Option A vs Option B without this input.

- **Joint Fabric provisonality** → Both options depend on provisional specification features. PHB Tiger Team should validate program timeline against Matter ratification schedule. If timeline is a risk, a Fabric-Sync-only interim path (sub-problem C only, with manual re-commissioning for A/B) should be defined as a fallback.

- **JCM implementation complexity** → Joint Commissioning Method requires mutual Vendor ID validation, cross-signed ICACs, and Anchor CAT management — in both options. → Mitigation: validate feasibility via existing reference implementations (jf-admin-app, jf-control-app) before mandating in PHB requirements.

- **Fabric Sync without Joint Fabric** → Without Joint Fabric, Fabric Sync can share device access but leaves the homeowner permanently dependent on the builder's NOC authority. This is not acceptable for the Ownership Transfer NFR. Joint Fabric is a necessary baseline; Fabric Sync is additive.

## Open Questions

1. **Builder ecosystem definition**: What constitutes the builder's ecosystem (on-site device, cloud platform, mobile tool)? PHB Tiger Team to answer — this governs JCM feasibility and option selection.

2. **JCM setup timing in Option B**: Can the builder provision and set up the homeowner's hub/controller on-site at job start, then immediately execute JCM before commissioning devices? Or does homeowner pre-provisioning have to happen independently?

3. **Security policy decision**: Does PHB Tiger Team endorse the principle that homeowner CA primacy from day one outweighs builder fleet management complexity? This is the deciding factor between Option A and Option B.

4. **Builder access scope post-handoff**: Is builder access fully revoked at handoff, or is scoped retention (e.g., warranty monitoring via Fabric Sync) required? Affects whether Fabric Sync is in or out of scope post-transfer.

5. **Joint Fabric provisional status acceptability**: Is the provisional specification status of Joint Fabric and JCM an acceptable program dependency, or is a non-provisional fallback path required?

6. **OEM implementation expectations**: Are PHB-targeted OEM ecosystems expected to implement Joint Fabric Administrator, Fabric Synchronizing Administrator, or both?
