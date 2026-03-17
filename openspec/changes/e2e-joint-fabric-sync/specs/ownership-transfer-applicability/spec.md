## ADDED Requirements

### Requirement: NFR decomposes into three independently assessable sub-problems
The PHB Ownership Transfer NFR SHALL be assessed against three distinct sub-problems: (A) CA/Identity Transfer — which entity controls the Certificate Authority and can issue or revoke NOCs; (B) Device Access Transfer — which entities can administer and control devices after handoff; and (C) Cross-Ecosystem Access — whether builder and homeowner ecosystems can co-exist with independently scoped access to devices. Any proposed solution SHALL be evaluated for coverage of each sub-problem independently.

#### Scenario: Joint Fabric satisfies sub-problems A and B
- **WHEN** a builder ecosystem acts as Joint Fabric Anchor Administrator and a homeowner ecosystem joins via Joint Commissioning Method (JCM)
- **THEN** the homeowner SHALL be able to receive full CA authority via `TransferAnchorRequest` / `TransferAnchorComplete` (sub-problem A) and SHALL be able to administer all devices on the Joint Fabric without re-commissioning (sub-problem B)

#### Scenario: Fabric Synchronization satisfies sub-problem C
- **WHEN** builder and homeowner ecosystems each operate as Fabric Synchronizing Administrators with independent fabrics
- **THEN** both ecosystems SHALL be able to access shared devices via bridged node endpoints on each other's Aggregator without transferring CA authority (sub-problem C)

#### Scenario: Neither technology alone satisfies all three sub-problems
- **WHEN** only Fabric Synchronization is used (no Joint Fabric)
- **THEN** the homeowner SHALL NOT gain CA authority over devices (sub-problem A gap) and builder SHALL remain the authoritative NOC issuer

### Requirement: Joint Fabric SHALL be the primary mechanism for CA and administrative transfer
A PHB-compliant Ownership Transfer solution SHALL use Joint Fabric as the mechanism for sub-problems A and B. The builder ecosystem SHALL act as the initial Joint Fabric Anchor Administrator. The homeowner ecosystem SHALL be onboarded as a Joint Fabric co-administrator via the Joint Commissioning Method (JCM). Ownership transfer SHALL be executed via `TransferAnchorRequest` / `TransferAnchorComplete` on the Joint Fabric Administrator cluster (0x0753).

#### Scenario: Builder commissions devices onto a Joint Fabric
- **WHEN** a builder commissions Matter devices onto a fabric where the builder's ecosystem is the Anchor Administrator
- **THEN** the builder's administrator SHALL hold the Anchor CA, all devices SHALL receive NOCs chaining to the Anchor RCAC, and the Joint Fabric Datastore SHALL reflect the commissioned node set

#### Scenario: Homeowner ecosystem joins via JCM
- **WHEN** the homeowner's ecosystem administrator executes the Joint Commissioning Method with the builder's Anchor Administrator
- **THEN** the homeowner's administrator SHALL receive a cross-signed ICAC from the Anchor CA, SHALL be assigned an Administrator CAT, and SHALL be able to administer all devices in the Joint Fabric Datastore

#### Scenario: Anchor transfer from builder to homeowner
- **WHEN** the homeowner's administrator invokes `TransferAnchorRequest` on the builder's Anchor Administrator with user consent on both sides
- **THEN** the builder's Anchor Administrator SHALL freeze the Joint Fabric Datastore (set `DeletePending`), the homeowner's administrator SHALL copy the Datastore, set itself as new Anchor, increment the Administrator CAT version, update all co-administrator NOCs, and invoke `TransferAnchorComplete`
- **THEN** the homeowner SHALL be the new Anchor Administrator with full CA authority

#### Scenario: Builder access revoked post-transfer
- **WHEN** the homeowner's administrator (new Anchor) increments the Administrator CAT version after `TransferAnchorComplete` and issues updated NOCs to all non-builder administrators
- **THEN** the builder's administrator SHALL no longer hold a valid Administrator CAT and SHALL NOT be able to exercise `Administer` privilege on Joint Fabric devices

### Requirement: Fabric Synchronization SHALL provide cross-ecosystem access continuity
For PHB scenarios requiring builder access retention (e.g., warranty, maintenance) or homeowner access to devices commissioned onto a builder's private fabric, Fabric Synchronization SHALL be used. Each ecosystem SHALL operate as a Fabric Synchronizing Administrator with an Aggregator endpoint. Both ecosystems SHALL commission each other's Aggregator, establishing bi-directional access to synchronized devices via bridged node endpoints. User consent SHALL be obtained by each ecosystem independently before sharing any device.

#### Scenario: Homeowner accesses builder-commissioned devices via Fabric Sync
- **WHEN** the builder's Fabric Synchronizing Administrator exposes a commissioned device as a bridged node endpoint on its Aggregator with the Administrator Commissioning Cluster present
- **THEN** the homeowner's Fabric Synchronizing Administrator SHALL be able to commission that device onto the homeowner's fabric without the builder re-pairing the device

#### Scenario: Builder retains scoped post-transfer access via Fabric Sync
- **WHEN** the homeowner has become the Joint Fabric Anchor Administrator and the builder's Fabric Synchronizing Administrator remains commissioned on the homeowner's fabric
- **THEN** the builder SHALL be able to read device state via bridged node endpoints according to ACL entries granted by the homeowner, without holding Administer privilege on the Joint Fabric

#### Scenario: User consent gates each device share
- **WHEN** a Fabric Synchronizing Administrator attempts to commission a synchronized device onto another ecosystem's fabric
- **THEN** the Administrator Commissioning Cluster SHALL be present on the bridged node endpoint only when the user has consented, and the commissioning SHALL NOT proceed without that consent

### Requirement: Combined Joint Fabric + Fabric Synchronization is the canonical PHB Ownership Transfer pattern
A fully compliant PHB Ownership Transfer implementation SHALL follow a staged workflow combining both technologies. The stages SHALL be: (1) Builder setup — devices commissioned onto Joint Fabric with builder as Anchor Admin; (2) Homeowner onboarding — homeowner joins Joint Fabric via JCM and optionally establishes Fabric Sync for any devices on builder's private fabric; (3) Transfer — `TransferAnchorRequest` executed, homeowner becomes Anchor Admin; (4) Post-transfer — builder access scoped or removed via Administrator CAT update, Fabric Sync retained or torn down per homeowner preference.

#### Scenario: Full staged transfer completes without device re-commissioning
- **WHEN** the four-stage combined workflow is executed end-to-end
- **THEN** all devices originally commissioned by the builder SHALL be accessible to the homeowner's ecosystem with full administrative privilege, and no device SHALL require a new commissioning pairing code or factory reset

#### Scenario: Transfer is non-disruptive to device operation
- **WHEN** `TransferAnchorRequest` and `TransferAnchorComplete` are executed
- **THEN** devices SHALL remain operational and reachable on the Joint Fabric throughout the transfer, and existing NOCs SHALL remain valid until the new Anchor Administrator issues updated credentials

### Requirement: Gaps in current specification coverage SHALL be documented for PHB Tiger Team review
The following gaps exist in current Matter specification coverage of the PHB Ownership Transfer NFR and SHALL be documented as open items requiring resolution before PHB requirements can be finalized.

#### Scenario: JCM remote consent gap is identified
- **WHEN** the builder and homeowner are not co-located at transfer time
- **THEN** the JCM flow SHALL require mutual user consent on both ecosystems simultaneously, and no asynchronous or delegated consent mechanism exists in the current specification — this gap SHALL be flagged

#### Scenario: Offline node transfer-blocking gap is identified
- **WHEN** one or more devices in the Joint Fabric are offline at the time `TransferAnchorRequest` is invoked
- **THEN** the Datastore StatusEntry `DeletePending` state SHALL block the transfer until offline nodes are resolved, and no specification mechanism exists to force-complete transfer — this gap SHALL be flagged

#### Scenario: Joint Fabric provisional status is identified as a dependency risk
- **WHEN** PHB program timeline is assessed against Matter specification ratification schedule
- **THEN** the provisional status of Joint Fabric support in the specification SHALL be recorded as a dependency risk, and the PHB Tiger Team SHALL determine whether an interim Fabric-Sync-only path is required

#### Scenario: Private-fabric device gap is identified
- **WHEN** a builder has devices commissioned only onto the builder's private fabric (not onto a Joint Fabric)
- **THEN** those devices SHALL NOT be transferable via `TransferAnchorRequest` and SHALL require re-commissioning onto the homeowner's fabric — this gap SHALL be flagged
