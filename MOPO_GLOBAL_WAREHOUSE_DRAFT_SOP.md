# MOPO GLOBAL WAREHOUSE, IMPORT & SERIALIZED INVENTORY DRAFT SOP
**Document ID:** MOPO-SOP-LOG-001 (DRAFT)  
**Scope:** Regional Central Warehouses (`NG-WH`, `DRC-WH`, `LR-WH`, `SL-WH`), Field Swap Hubs, Quarantine/Discharge Bays & China Import Operations (`MPCN`)  
**Systems & Governance:** Odoo 19 ERP (Enterprise), MPCN Direct Import Portal, MOPO Field App, Finance Month-End Close  

---

## 1. Purpose & Operational Scope
This Standard Operating Procedure (SOP) establishes a single, auditable global operating standard across all MOPO African markets (**Nigeria, Democratic Republic of Congo, Liberia, and Sierra Leone**). It governs physical warehouse zoning, barcode/QR serialisation, receiving QA, lithium-ion battery storage and safe discharge/recycling, cycle counting, direct import corridor governance with **MPCN (China)**, Segregation of Duties, physical/transit security, and month-end financial reconciliation.

---

## 2. Standardized 5-Zone Warehouse Layout & Odoo Digital Twin
Every Regional Central Warehouse must maintain five clearly demarcated physical zones mapped 1:1 to Odoo 19 internal locations:

| Physical Zone | Odoo 19 Location | Purpose & Access Rules |
| :--- | :--- | :--- |
| **Zone A — Inbound Quarantine & QA Bay** | `[WH]/Input` | Uninspected containers arriving from ports sit here until serial numbers and voltage/health QA pass within 48 hours. |
| **Zone B — High-Security Serialized Vault** | `[WH]/Stock` | Restricted-access storage for QA-approved `MOPO50`, `MOPOMax`, `Swap Chargers`, and `Solar Hub Kits` governed by FIFO/FEFO. |
| **Zone C — Hub Replenishment Staging** | `[WH]/Output` | Pre-kitted pallets staged by Monday–Friday last-mile dispatch route awaiting driver waybill sign-off. |
| **Zone D — Fire-Rated Battery Quarantine & Discharge Bay** | `[WH]/Refurbishment & Faulty` | Isolated, fire-rated bay for damaged/faulty packs returned from Swap Hubs; strictly segregated from healthy stock. |
| **Zone E — Consumables & MRO Spares** | `[WH]/Stock/Zone-E-MRO-Spares` | Bulk-tracked non-serialized items (tamper-evident QR labels, connectors, fuses, PPE, packaging) governed by Min/Max rules. |

---

## 3. Unique Serialisation & Tamper-Evident Labelling
* **Mandatory Unique Serial Format:** Every battery, swap charger, and solar hub kit must carry a scannable barcode/QR label following `[COUNTRY]-[SKU]-[SEQ]` (e.g., `DRC-M50-001`, `NG-MAX-014`).
* **Tamper-Evident Seals:** Apply tamper-evident security labels across battery enclosures before release to Swap Hubs. Any unit returning with broken seals or removed QR labels triggers an immediate exception log.
* **Odoo System Enforcement:** Zero stock movements may occur in Odoo without scanning the exact serial number. Field agents operate offline via the **MOPO App** and must complete end-of-shift syncs daily before hub closing.

---

## 4. Inbound Receiving & 48-Hour Dock-to-Stock QA
* **48-Hour SLA:** All arriving containers and inter-warehouse transfers must be unloaded into **Zone A**, physically inspected, voltage-tested, serial-scanned, and validated in Odoo within **48 hours** of arrival.
* **Three-Way Match:** Warehouse Supervisors must match the **MPCN Commercial Invoice / Packing List**, **Signed Waybill / Tally Sheet**, and **Odoo Receipt** before moving stock into **Zone B (`Stock`)**.
* **Short-Shipments & Transit Damage:** Any missing or damaged unit at unloading must be photographed, documented on the carrier delivery note, and reported to Logistics and Finance within **24 hours** for supplier/marine insurance claims.

---

## 5. Lithium-Ion Shelf-Life, Storage & Cycle Count Controls
* **180-Day Shelf-Life Limit & 90-Day Balance Charging:** Static lithium-ion batteries must not sit unissued beyond **180 days**. Any battery stored in **Zone B** for **90 days** must undergo a logged balance-charge cycle in **Zone A/D**.
* **Weekly & Monthly Physical Counts:**
  * **Every Friday:** Blind physical serial counts across all Field Swap Hubs and Central Warehouses, reconciled in Odoo by **Monday noon**.
  * **Month-End (30th):** Wall-to-wall physical count across all 4 countries.
* **Formal Year-End Audit Cut-Off Protocol:**
  * **Transaction Freeze:** All non-emergency warehouse transfers freeze during the scheduled year-end count window.
  * **Goods-in-Transit (GIT) & Agent Consignment:** Inter-warehouse trucks sit in Odoo's virtual `In-Transit` location verified by signed waybills; sea shipments are cut off strictly by Bill of Lading Incoterms (`FOB` vs. `CIF`).
  * **Blind Second-Count Recounts:** Any variance >0 units triggers an immediate blind second count by an independent verifier before posting.

---

## 6. Reverse Logistics, Safe Battery Discharge & Certified Recycling
Because lithium-ion battery safety regulations and **China OEM (MPCN)** technical standards strictly restrict heavy cell-level repairs in African field locations, reverse logistics follows a safety-first triage workflow:

* **Milk-Run Backhaul Rule:** Every outbound Monday–Friday replenishment truck delivering healthy batteries to Field Swap Hubs **must backhaul** all tagged faulty/damaged packs on the return trip (zero empty-mile waste).
* **Safe Quarantine & Controlled Discharge (Zone D):**
  * Upon arrival at the Central Warehouse, faulty packs are scanned into **Zone D (`Refurbishment & Faulty`)** inside fire-rated containment.
  * Local technicians are strictly limited to **external diagnostics, firmware resets, and non-cell mechanical swaps** (external cables, connectors, labels).
  * Damaged or compromised packs failing safety triage undergo **controlled cell discharging/draining** to render them electrically inert and prevent thermal runaway.
* **Certified Recycling & OEM Warranty Recovery:**
  * Inert, non-recoverable battery packs are transferred to **certified local e-waste/battery recycling partners** with official destruction/recycling certificates logged in Odoo.
  * Manufacturing defects within warranty are documented with serial photos and diagnostic logs for **MPCN OEM warranty replacement credits**.

---

## 7. Month-End Finance Close & Valuation Governance
* **Business Day +2 Reporting:** Day 1 of each month is dedicated to final Odoo reconciliation and posting all freight, clearing, and duty bills via **Odoo Landed Costs** so Finance receives a 100% reconciled valuation report by **Business Day +2**.
* **AVCO Integrity:** All freight, marine insurance, port duties, and inland haulage bills must be attached to Odoo `Receipts` prior to close so Balance Sheet asset values reflect true landed cost.
* **>30-Day Quarantine Impairment Review:** Any unit remaining in **Zone D (`Refurbishment & Faulty`)** beyond **30 days** is flagged automatically on the close schedule for Finance impairment/recycling provisioning.

---

## 8. Segregation of Duties (SoD) & Tiered Approval Matrix
* **System Role Separation:** Warehouse Storekeepers and Field Agents have Odoo permissions strictly limited to barcode scanning and executing approved transfers—they **cannot** validate `Inventory Adjustments` or `Scrap` orders.
* **48-Hour Variance Investigation & CAPA:** Every missing or tampered serial undergoes a mandatory **48-hour root-cause investigation** categorized into: *(1) Process / Odoo Posting Error*, *(2) Transit / Handling Damage*, or *(3) Theft / Tampering*. Unresolved losses escalate to Finance, Insurance claims, and HR disciplinary procedures.

| Adjustment / Write-Off Value (USD) | Required Root-Cause Evidence | Mandatory Approvers |
| :--- | :--- | :--- |
| **$1 – $250** | Signed count sheet + 48-hr investigation log + security check | Regional Inventory Lead **+** Country Finance Controller |
| **> $250 (or Suspected Tampering/Theft)** | Formal CAPA report + CCTV/seal audit + police/insurance filing | Head of Logistics & Inventory **+** Chief Financial Officer (CFO) |

---

## 9. Physical Security, Secure Transit & Insurance Governance
* **Facility Access & CCTV:** Restricted badge/biometric access and visitor logs for **Zone B** vaults; 24/7 HD CCTV covering loading bays, serialized vaults, and **Zone D** discharge cages with minimum **60–90 day** video retention.
* **Inland Haulage Security:** Contracted 3PL trucks must carry GPS tracking and numbered tamper-evident container/door seals verified at dispatch and arrival; high-value DRC/Nigeria corridors require vetted escorts and strict axle-weight compliance prior to weighbridges.
* **Marine & Goods-in-Transit (GIT) Insurance:** Active cargo insurance from China port loading through inland delivery; any transit accident or seal breach must be notified to the insurer within **24 hours**.

---

## 10. Import Corridor Control (`MPCN`), Customs & Capacity Gatekeeping
* **Direct Import Control with MPCN (China):** Transition import execution from passive third-party reliance (**BDP**) toward active direct management alongside MOPO's China subsidiary (**MPCN**)—enforcing pre-shipment container loading inspections, FCL container optimization, and milestone tracking from China port departure to warehouse arrival.
* **Multi-Country Port Corridors & 14–21 Day Pre-Arrival Filing:** Submit all customs paperwork (`Form M/SONCAP` for Nigeria; `BESC/FERI` and duty exemptions for DRC) **14–21 days before vessel arrival** across MOPO's core entry corridors:
  * **DRC West (Kinshasa):** China ➔ **Pointe-Noire (Congo-Brazzaville)** ➔ feeder vessel to **Matadi** ➔ inland haulage to **Kinshasa** *(75–85 day total lead time)*.
  * **DRC South-East (Lubumbashi):** China ➔ **Dar es Salaam (Tanzania)** ➔ Southern/Central transit corridor to **Lubumbashi** *(70–80 day total lead time; benchmarked closely for fuel/corridor cost efficiency)*.
  * **West Africa:** **Lagos (Apapa/Onne)** *(65–75 days, factoring port congestion)*, **Monrovia** *(60–65 days)*, and **Freetown** *(60–65 days)*.
* **Destination Capacity & JIT Window:** Verify physical floor space, racking, and charging readiness before releasing rollout kits; target port arrival **14–21 days prior** to installation `Need-By Date` to avoid demurrage while preserving 180-day battery shelf life.
* **48-Hour Install-Site Surplus Return:** Unused mounting hardware, cables, or uncommissioned chargers from new hub launches must be returned and scanned back into Central Warehouse stock within **48 hours** of site sign-off.

---

## 11. S&OP Alignment, Floor Coaching Cadence & Odoo Change Control
* **Weekly / Bi-Weekly S&OP Cadence:** Joint alignment between Rollout/Commercial, Demand Planning, **MPCN Procurement**, and Finance to lock rolling 12-week rollout schedules, FCL container consolidations, and air-vs-sea expedite decisions.
* **Hands-On Floor Coaching Rhythm:** Country Warehouse Supervisors lead **daily 15-minute stand-ups**; Head of Logistics leads **weekly 30-minute 5-KPI reviews** *(demand accuracy, hub stockouts, count accuracy, quarantine/discharge turnaround, and corridor lead-time adherence)* and **monthly 20-point compliance audits**, scaling new markets via a standardized **4-role launch pod** (*Country Inventory Lead, Storekeeper, Safety/Diagnostics Tech, Hub Dispatch Coordinator*).
* **Odoo Change-Control Governance:** No changes to Odoo product categories, valuation methods (`AVCO`), scrap/recycling reasons, or warehouse location hierarchies may be deployed to production without joint sign-off from **Logistics, Engineering, and Finance** and staging sandbox verification.
