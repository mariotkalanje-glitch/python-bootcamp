# MOPO Country Director Live Inventory Control Tower
**Built by:** Mariot Margeson Kalanje  
**Tools Used:** Odoo Online • Python • PostgreSQL • Metabase (Open Source)  

---

## Why I Built This
Country Directors and Area Managers in Nigeria, DRC, Liberia, and Sierra Leone work in fast-moving field environments. They should not have to click through ten different ERP menus just to see which Swap Hubs are running low on batteries or when the next China shipment is due.

I built this simple, live **Control Tower** so leaders can open one clean screen on their phone or laptop and immediately see what needs attention—without buying extra software licenses.

---

## How It Works (In 3 Simple Steps)
1. **Odoo Online (Source of Truth):** Every battery, swap charger, and solar hub kit is tracked by its unique serial number as it moves from the Central Warehouse to Field Swap Hubs or Quarantine bays.
2. **Python Sync Script (Automatic Bridge):** A lightweight Python script connects securely to Odoo Online, pulls the latest stock balances and serial locations in 3 seconds, and updates a clean reporting database. *(In daily operations, this runs automatically every 15 minutes in the background.)*
3. **Metabase Live Screen (One-Glance Visibility):** Metabase reads that clean data and displays simple charts and tables that anyone can understand at a glance.

---

## What Leaders See on One Screen
* **Stock by Country & Hub:** A clear bar chart showing how many units sit in Central Warehouses, Field Swap Hubs, and Faulty/Quarantine bays across Nigeria, DRC, Liberia, and Sierra Leone.
* **Swap Hub Replenishment Watchlist:** Shows which hubs need Monday–Friday battery deliveries and how many faulty units are due for backhaul.
* **12-Week China (`MPCN`) Rollout & Order Plan:** Shows upcoming hub launches, when containers must be ordered from China, and expected landed costs.
* **Month-End Finance Check:** Confirms that physical serial counts match financial asset values with zero surprises.
* **Live Serial Stock Feed:** Updates directly from Odoo Online whenever new stock arrives or transfers are completed.

---

## Business Value for MOPO
* **Prevents Hub Stockouts:** Area Managers spot low battery buffers early and send replenishment trucks before customers are turned away.
* **Zero Extra License Cost:** Uses free, open-source Metabase so Country Directors and field leaders get live visibility without paying for extra ERP seats.
* **Faster Monthly Close:** Keeps physical warehouse counts and Finance numbers aligned every single week.
