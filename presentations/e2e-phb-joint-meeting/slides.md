---
theme: default
title: E2E and PHB Tiger Team Joint Session
highlighter: shiki
lineNumbers: false
drawings:
  persist: false
transition: slide-left
css: unocss
---

<style>
.slidev-layout footer {
  position: absolute;
  bottom: 12px;
  left: 0;
  right: 0;
  text-align: center;
  font-size: 11px;
  color: #666;
}
</style>

# E2E and PHB Tiger Team Joint Session

**Ownership Transfer NFR: Joint Fabric & Fabric Synchronization**

March 19, 2026

**E2E Tiger Team:**  
Robert Farnum, Comcast — Chair  
Austin Pahl — Vice Chair

**PHB Tiger Team:**  
Steve Kaufer — Chair  

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance</footer>

---

# CSA Policy Reminders

<div style="font-size: 0.72em; line-height: 1.5">

**Participation Notice:** You are participating here as a member company of the Connectivity Standards Alliance (Alliance) and your organization has signed the Membership Agreement; you are responsible to be aware of its contents and your obligations with regards to it. Activities must adhere to Alliance Policies, Processes and Procedures as well as basic principles such as fairness, due process, respect for minority opinions, and common sense.

**Code of Conduct Notice:** The Alliance is committed to creating a safe and healthy environment that promotes respect, dignity, integrity, professionalism, ethical behavior and compliance with applicable laws and regulations. Your participation here is subject to the Alliance Code of Conduct.

**Confidentiality Notice:** You are required to keep all discussions and documents CONFIDENTIAL to the Alliance member companies of record.

**Recording of Meeting:** If this meeting is being recorded, the purposes of the recording are to provide the opportunity for those who are unable to join this session the ability to listen to this session later and meet their attendance requirements, and to ensure that accurate minutes of the meeting can be prepared. If you do not agree to the meeting being recorded, please announce your disagreement and the session moderator will excuse you from the meeting. The recording will be available on Causeway for 30 days after which it will be deleted in accordance with the Alliance's Record Retention Policy.

**IPR Policy Notice:** In connection with the development of an Alliance deliverable that requires use of patented inventions, the use of patented inventions shall be governed by the Alliance IPR Policy.

**Antitrust Risk Notice:** Attendees are reminded that participation in industry fora involves the potential for antitrust concerns or risks. To avoid such concerns and risks, participants should carefully observe Alliance Antitrust Guidelines.

*This slide only provides a summary of Alliance policies. Full text: https://csa-iot.org/resources/governing-documents/*

</div>

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 2</footer>

---

# Agenda

| Time | Topic |
|------|-------|
| 0–5 min | **Context & Goals** — Transfer Ownership NFR background, what we're investigating, why a joint session |
| 5–12 min | **Technology Primer** — Joint Fabric and Fabric Synchronization concepts |
| 12–22 min | **System Lifecycle: Installation & Ongoing Operations** — Builder installation phase & homeowner post-occupancy phase |
| 22–37 min | **PHB Perspective: Open Discussion** — Six open questions |
| 37–40 min | **Wrap-Up** — What did we learn? What's next? |

<br/>

> **Goal for today**: Build shared understanding — not make decisions.

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 3</footer>

---

# Context & Goals

## The PHB Ownership Transfer NFR

The Pro Home & Buildings (PHB) Tiger Team has an open requirement:

> *A Matter-native mechanism that allows a builder or installer to commission and configure devices, then hand off ownership and control to the homeowner.*

**What makes this hard:**
- System must support both initial installation lifecycle and long-term operational lifecycle
- Builder and homeowner are different entities with different ecosystems
- Devices are commissioned before the homeowner takes occupancy
- The builder must eventually lose all access — cleanly and verifiably
- Post-occupancy: homeowner needs to grant/revoke temporary access to service providers for warranty, maintenance, and addon installations

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 4</footer>

---

# Context & Goals

## What is the E2E and PHB TT Investigating?

E2E is analyzing whether **Joint Fabric**, **Fabric Synchronization**, or a combination of both can satisfy the PHB Ownership Transfer NFR.

**Scope:**
- Decompose the NFR into discrete technical requirements
- Map Joint Fabric capabilities to those requirements
- Map Fabric Synchronization capabilities to those requirements
- Identify combined scenarios and gaps

**What E2E does not know:**  
The builder and homeowner workflows — that's PHB's domain.

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 5</footer>

---

# Context & Goals

## Why a Joint Session?

Neither team has full visibility into the problem alone.

| Team | Brings |
|------|--------|
| **PHB** | Builder workflows, homeowner UX, operational constraints, fleet management realities |
| **E2E** | Matter specification knowledge — Joint Fabric, Fabric Synchronization, JCM, CAT-based admin |

**This is the first of a series of collaborative sessions.**  
Today: build shared understanding of the use case and the available mechanisms.

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 6</footer>

---

# Technology Primer

## Joint Fabric — Core Concepts

| Term | Definition |
|------|------------|
| **Anchor Administrator** | The designated primary admin of a Joint Fabric; holds the Joint Fabric Datastore and controls who else can administer |
| **Joint Fabric Datastore** | Shared cluster (0x0752) that stores device, group, and admin information across the joint fabric |
| **JCM** | Joint Commissioning Method — the protocol by which two Matter ecosystems mutually cross-sign ICACs to form a Joint Fabric |
| **Joint Fabric Administrator** | Any ecosystem that has joined the Joint Fabric via JCM and holds admin privileges (cluster 0x0753) |

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 7</footer>

---

# Technology Primer

## Joint Fabric — Admin Management

| Term | Definition |
|------|------------|
| **Administrator CAT** | Case Admin Tag — a credential embedded in NOCs that grants `Administer` privilege on devices in the Joint Fabric |
| **CAT Version Rotation** | The mechanism by which the Anchor Administrator revokes an administrator's access: increment the CAT version, re-issue NOCs to remaining admins, update ACLs — the removed admin's old NOC no longer grants access |

**Key property of CAT version rotation:**  
The Anchor Administrator can execute this **unilaterally** — no coordination with the removed admin is required.  
All devices must be reachable at time of revocation.

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 8</footer>

---

# Technology Primer

## Anchor Transfer Ownership

**Anchor Transfer** is the mechanism by which the Anchor Administrator role changes hands in a Joint Fabric.

| Term | Definition |
|------|------------|
| **TransferAnchorRequest** | Command that transfers Anchor Administrator role from current Anchor to a designated co-administrator |
| **New Fabric Creation** | Transfer creates a new fabric with a new Fabric ID; all devices receive updated NOCs under the new Anchor's RCAC |
| **CAT Counter Reset** | The new fabric resets Administrator CAT version counters to zero — providing a fresh version limit for future admin lifecycle management |

**Key properties:**
- Requires **coordination** between current and new Anchor (typically in-person or out-of-band)
- All devices must be **reachable** during transfer
- After transfer, new Anchor holds root of trust and controls Joint Fabric Datastore
- Enables builder → homeowner handoff with clean root CA transfer

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 9</footer>

---

# Technology Primer

## Fabric Synchronization — Core Concepts

| Term | Definition |
|------|------------|
| **Aggregator Node** | A device that hosts `BridgedDeviceBasicInformation` entries representing devices from another fabric |
| **Bridged Device Access** | Allows a node on one fabric to appear and be controlled from another fabric via the aggregator |
| **Cross-Ecosystem Commissioning** | Using the Commissioner Control Cluster to commission a device from a remote ecosystem onto the local fabric |

**Fabric Sync in the PHB context:**  
Enables a homeowner's ecosystem to access builder-commissioned devices without joining the same fabric — relevant where builder and homeowner ecosystems remain separate.

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 10</footer>

---

# System Lifecycle: Installation & Ongoing Operations

## Phase 1: Builder/Contractor Installation

*(Builder-First model — confirmed working March 2 joint session)*

During construction, the builder's ecosystem holds the **Anchor Administrator** role.

**Installation Flow:**
1. Builder commissions devices as Anchor Administrator
2. Contractors (HVAC, electrical, security) join as co-admins via Administrator CAT
3. Contractors revoked collectively by CAT version increment when work complete
4. Builder and homeowner ecosystems form Joint Fabric via JCM
5. At occupancy handoff: `TransferAnchorRequest` → homeowner becomes Anchor (new fabric, CAT counters reset)
6. Builder installation access revoked via CAT version rotation

**Phase Characteristics:**  
Builder controls installation. Formal transfer at occupancy. Multiple contractors coordinate under builder's anchor.

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 11</footer>

---

# System Lifecycle: Installation & Ongoing Operations

## Phase 2: Post-Occupancy Operations

*(Homeowner-First model — warranty, addons, ongoing maintenance)*

After occupancy, homeowner holds **Anchor Administrator** role; service providers operate as co-admins.

**Post-Occupancy Flow:**
1. Homeowner's ecosystem holds Anchor Administrator role (either from day one or via Anchor Transfer)
2. Service providers (warranty, HVAC maintenance, addon installers) join as **co-administrators** via JCM
3. Providers commission additional devices or service existing ones
4. When service complete: homeowner revokes provider access via CAT version rotation

**Phase Characteristics:**  
Homeowner controls long-term system. Service providers join temporarily for specific work. No transfer events needed between service appointments.

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 12</footer>

---

# System Lifecycle: Installation & Ongoing Operations

## Lifecycle Phase Characteristics (1/2)

| Dimension | Installation Phase (Builder-First) | Post-Occupancy Phase (Homeowner-First) |
|-----------|---------------|-----------------|
| Anchor at setup | Builder | Homeowner |
| Transfer step required | Yes — `TransferAnchorRequest` | No |
| Remote consent gap | Yes (parties may not be co-located) | Eliminated |
| Device NOC root of trust | Builder RCAC → transferred | Homeowner RCAC from day one |
| Long-lived entity holds CA | No (until transfer) | Yes |
| Datastore owner | Transfers with Anchor | Homeowner from day one |

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 13</footer>

---

# System Lifecycle: Installation & Ongoing Operations

## Lifecycle Phase Characteristics (2/2)

| Dimension | Installation Phase (Builder-First) | Post-Occupancy Phase (Homeowner-First) |
|-----------|---------------|-----------------|
| Typical timeframe | Pre-occupancy construction | Post-occupancy lifetime |
| Admin lifecycle | Builder → contractors → revoke → transfer to homeowner | Homeowner → service providers → revoke after service |
| CAT counter reset | Yes — Anchor Transfer at occupancy resets to zero | No reset — continuous homeowner ownership |
| Fabric Sync role | Optional — if builder/homeowner use separate ecosystems | Optional — service provider monitoring |
| Fleet management | Builder manages N properties as anchor | Homeowner manages 1 property; providers join N properties |

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 14</footer>

---

# PHB Perspective: Open Discussion

## Q1 — What Constitutes the Builder's Ecosystem?

**PHB Answer:** The builder's ecosystem follows **Scenario 2: Single Hub** (per Matter PHB TT June 16, 2025).

| | |
|---|---|
| **Hub** | Single central hub/controller brought to each job site — all installers commission to it |
| **Commissioning tool** | Most likely mobile with ephemeral credentials (desktop also possible) |
| **Cloud** | Possibly cloud-connected for fleet management across properties |

**Why not Scenario 1 (Multiple Hubs)?**  
Each installer bringing their own hub requires bridging or device transfer — too complex. Scenario 2 matches residential building practice.

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 15</footer>

---

# PHB Perspective: Open Discussion

## Q2 — When Does JCM Happen?

JCM timing differs across the two lifecycle phases.

**Installation Phase (Builder Anchor):**
- Builder commissions devices as Anchor Administrator
- Builder and homeowner ecosystems form Joint Fabric via JCM (if homeowner ecosystem exists during construction)
- At occupancy: Anchor transfers to homeowner via `TransferAnchorRequest`

**Post-Occupancy Phase (Homeowner Anchor):**
- Homeowner holds Anchor Administrator role
- Service providers join via JCM when work is needed (warranty visit, addon installation, maintenance)
- Service provider revoked via CAT version rotation when work complete

**Question for PHB:**  
During installation: does the homeowner ecosystem exist? If so, when does JCM occur—at job start, out-of-band before construction, or after handoff?

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 16</footer>

---

# PHB Perspective: Open Discussion

## Q3 — Installation Phase: Who Should Hold the Root CA?

A key architectural question: **who should hold root trust during the construction phase?**

**Builder Anchor (confirmed working model):**
- Builder holds RCAC during construction as Anchor Administrator
- Contractors join as co-admins; revoked when their work completes
- At occupancy: builder transfers Anchor to homeowner via `TransferAnchorRequest`
- Clean handoff with CAT counter reset

**Question for PHB:**  
What are the operational constraints during construction? Is it feasible for homeowner systems to be provisioned and accessible before commissioning begins?

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 17</footer>

---

# PHB Perspective: Open Discussion

## Q4 — Removing Installation or Service Access via CAT Version Rotation

In both lifecycle phases, temporary admin access is revoked the same way:

1. Anchor Administrator **increments the Administrator CAT version**
2. Updated NOCs are issued to all **remaining** administrators (revoked party excluded)
3. ACL entries are updated across all devices
4. Revoked party's old NOC no longer grants `Administer` privilege

**Key properties:**
- Homeowner executes this **unilaterally** — no builder coordination required
- **Constraint**: all devices must be reachable at time of revocation

**Question for PHB:**  
Is the offline-node constraint a concern for your scenarios? Are there devices that may be unreachable at handoff time?

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 18</footer>

---

# PHB Perspective: Open Discussion

## Q5 — Builder Fleet Management During Installation

**Builder as Anchor Administrator during construction:**
- Builder controls one anchor fabric per property; manages N properties simultaneously
- Contractors join as co-admins under builder's anchor
- Contractors revoked collectively via CAT version rotation when work completes
- At occupancy: Anchor transfers to homeowner

**PHB Answer:**  
Builders currently manage fleet operations through **out-of-band management** using manufacturer-specific commissioning tools and cloud synchronization.

**Implications:**  
This suggests that Matter-native fleet management capabilities (tracking device-to-property relationships, coordinating contractor access across N properties) may need to integrate with existing builder tools and cloud platforms.

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 19</footer>

---

# PHB Perspective: Open Discussion

## Q6 — ISP Equipment Transfer Use Case

The March 2 joint session highlighted ISPs as a potential beneficiary of the ownership transfer mechanism.

**The ISP scenario:**
- ISP provisions equipment (e.g., router/NIM device) at initial service setup
- When property changes occupants, ownership must transfer without new hardware or a truck roll
- Under either Anchor Transfer or the Post-Occupancy co-admin model, the ISP re-enrolls under the new occupant

**PHB Answer:**  
ISP equipment transfer **has not been discussed** by the PHB AG or the Matter PHB TT — likely out of scope for the current NFR.

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 20</footer>

---

# Wrap-Up

## What Did We Learn Today?

*[To be captured during the session]*

<br/>

## What Do We Explore Next?

*[To be determined from discussion]*

<br/>

## Agreed Next Steps

| Action | Owner | Due |
|--------|-------|-----|
| | | |

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 20</footer>

---

# Questions?

<footer>Matter E2E TT © 2023 Connectivity Standards Alliance &nbsp;&nbsp; 21</footer>
