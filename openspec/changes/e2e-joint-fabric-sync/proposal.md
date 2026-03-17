## Why

The Pro Home and Builders (PHB) Tiger Team has an open "Ownership Transfer NFR"—the need for a Matter-native mechanism that allows a builder or installer to commission and configure devices, then hand off ownership and control to a homeowner. It is not yet established which Matter technology or combination of technologies satisfies this requirement. Joint Fabric and Fabric Synchronization each address different aspects of multi-admin and cross-ecosystem scenarios; this change investigates their applicability—individually and together—to determine what solutions exist today and what gaps remain.

### Context from E2E/PHB Joint Meeting — March 2, 2026

The following decisions and observations from the March 2 joint meeting inform this change:

- **Builder-First as the working model**: During initial installation (e.g., new home construction), the builder acts as the Anchor Administrator for the Joint Fabric. This aligns with Builder-First (Option A) in the design.
- **Multi-contractor access via co-admin CAT**: Various contractors (HVAC, electrical, security) are temporarily onboarded as co-administrators. Their access is revoked collectively by incrementing the Administrator CAT version — no need to invalidate individual credentials each time contractors come and go.
- **CAT version exhaustion concern raised and addressed**: Concern was raised about exhausting the Administrator CAT version space (stored as a short integer, allowing tens of thousands of versions). Chris clarified that an Anchor Transfer operation effectively resets the CAT counters to zero by creating a new fabric — mitigating the concern.
- **Property sale triggers Anchor Transfer**: When a property is sold, the Anchor Administrator role transfers from the builder to the new homeowner's chosen ecosystem, delivering the home with smart devices already commissioned and functional.
- **ISP use case**: The ownership transfer mechanism is directly applicable to ISPs — enabling transfer of service plans and equipment (e.g., a router NIM device) to new occupants without new hardware or a truck roll.

## What Changes

- **Ownership Transfer NFR Analysis**: Examine the PHB Tiger Team's Ownership Transfer NFR and decompose it into discrete technical requirements
- **Joint Fabric Applicability**: Identify which Joint Fabric capabilities (anchor transfer, multi-admin datastore, JCM) map to PHB ownership transfer requirements
- **Fabric Synchronization Applicability**: Identify which Fabric Synchronization capabilities (aggregator, bridged node access, cross-ecosystem commissioning) map to PHB ownership transfer requirements
- **Combined Scenario Mapping**: Identify scenarios where Joint Fabric and Fabric Synchronization together satisfy requirements that neither covers alone
- **Gap Identification**: Document requirements not addressable by either technology in their current form

## Capabilities

### New Capabilities
- `ownership-transfer-applicability`: Analysis of how Joint Fabric and/or Fabric Synchronization apply to the PHB Ownership Transfer NFR, including scenario coverage, combined use cases, and identified gaps

### Modified Capabilities
<!-- No existing specifications are being modified -->

## Impact

**Reference Specifications:**
- Joint Fabric Datastore Cluster (0x0752)
- Joint Fabric Administrator Cluster (0x0753)
- Fabric Synchronization (`multi_admin/fabric_synchronization.adoc`)
- Multi-Admin fabric model (`multi_admin/multi_admin.adoc`)
- Commissioner Control Cluster

**Stakeholders:**
- PHB Tiger Team
- Multi-admin working group
- Matter ecosystem integrators (builders, OEMs, homeowner platforms)

---

## Open Discussion: Homeowner-First vs Builder-First Anchor Model

The March 2 joint meeting confirmed **Builder-First** as the current working model for PHB. However, the Homeowner-First alternative remains architecturally viable and warrants explicit comparison given the security primacy principle (homeowner should outlast the builder). The following questions and considerations are raised for PHB Tiger Team resolution.

### Model Comparison

| Dimension | Builder-First (current working model) | Homeowner-First |
|---|---|---|
| Anchor at setup | Builder | Homeowner |
| Transfer step required | Yes — `TransferAnchorRequest` | No |
| Remote consent gap | Yes (parties may not be co-located) | Eliminated |
| Device NOC root of trust | Builder RCAC → transferred | Homeowner RCAC from day one |
| Homeowner system provisioning | After builder handoff | Before or during construction |
| Contractor access revocation | CAT version rotation (builder as Anchor) | CAT version rotation (homeowner as Anchor) |
| CAT counter reset | Via Anchor Transfer at property sale | N/A — homeowner holds Anchor throughout |
| Datastore owner | Transfers with Anchor | Homeowner from day one |
| Fabric Sync role | Central — bridges private-fabric gap | Optional — monitoring/warranty only |
| ISP equipment transfer | Supported via Anchor Transfer | Supported via CAT rotation |
| Long-lived entity holds CA | No (until transfer) | Yes |

### Questions for PHB Tiger Team

**1. What constitutes the builder's ecosystem?**
E2E does not have full visibility into PHB builder workflows. The answer shapes whether Homeowner-First is operationally feasible. Is the builder's ecosystem:
- A provisioned hub or controller device brought to each job site?
- A cloud-connected platform managing a fleet of properties?
- A mobile commissioning tool with ephemeral credentials?
The answer determines whether the builder can participate in JCM as a co-administrator, and when and how JCM setup occurs relative to the job timeline.

**2. Can the builder set up the homeowner's ecosystem to start? Does JCM have to happen before the job?**
In Homeowner-First, a pre-existing homeowner fabric must exist before the builder can commission devices onto it. Options include:
- Builder provisions the homeowner's hub/controller on-site at job start, then immediately joins it via JCM before commissioning devices
- JCM between builder and homeowner ecosystems is established out-of-band before the job (e.g., via builder portal, homeowner app authorization)
- Homeowner pre-provisions their system independently before construction begins

PHB should clarify which workflows are realistic for their target scenarios.

**3. Multi-contractor co-admin model and CAT version rotation**
The March 2 meeting confirmed the pattern: multiple trade contractors (HVAC, electrical, security) are onboarded temporarily as co-administrators using the Administrator CAT, then revoked collectively by incrementing the CAT version. This is a clean, scalable mechanism under both Builder-First and Homeowner-First. One nuance worth tracking: in Builder-First, the Anchor Transfer at property sale resets CAT counters to zero (new fabric is created), addressing the long-term concern about version exhaustion across many build cycles. In Homeowner-First, there is no such reset event — any version exhaustion would need to be managed by the homeowner or their ecosystem provider.

**4. Security primacy: homeowner should outlast the builder**
A key architectural principle for PHB: the homeowner is the permanent, long-lived occupant of the property. The builder is a transient participant. From a security standpoint, it is architecturally preferable for the long-lived entity to hold the root certificate authority — not to receive it via transfer after the transient party is done. This argues in favor of Homeowner-First, where the homeowner's RCAC is the root of trust from the moment the first device is commissioned. Builder fleet management complexity (managing N per-property co-admin relationships) must give way to home ownership of the certificate chain.

**5. Builder removal in Homeowner-First: Administrator CAT version rotation**
In Homeowner-First, there is no `TransferAnchorRequest` to execute at handoff — but the builder's co-admin access still needs to be revoked. The mechanism is the same as post-transfer revocation in Builder-First: the Anchor Administrator (homeowner) increments the Administrator CAT version, issues updated NOCs to all remaining administrators (excluding the builder), and updates ACL entries across all devices. This effectively removes the builder's `Administer` privilege. The homeowner can execute this unilaterally at any time without coordination with the builder.

This is a clean revocation model, but it does require all devices to be reachable at time of revocation (same offline-node constraint as `TransferAnchorRequest`).

**6. Builder fleet management in Homeowner-First**
If each homeowner has their own Joint Fabric (Homeowner-First), the builder's ecosystem must join N separate Joint Fabrics — one per property — each with a distinct cross-signed ICAC. This is operationally more complex than a single builder-controlled Anchor fabric. However, this complexity is the correct trade-off if security primacy (homeowner holds CA) is the governing principle. The PHB Tiger Team, who understands the builder's operational model, should confirm this trade-off is acceptable.

**7. ISP equipment transfer use case**
The March 2 meeting highlighted ISPs as a key beneficiary: ownership transfer enables service plan and equipment (e.g., router NIM device) handoff to new occupants without new hardware or a truck roll. This use case applies cleanly under Builder-First via Anchor Transfer. Under Homeowner-First it would require the ISP to be onboarded as a co-administrator on the homeowner's fabric, with its access managed via CAT rotation at occupancy change. PHB should confirm which ISP workflow model is intended.
