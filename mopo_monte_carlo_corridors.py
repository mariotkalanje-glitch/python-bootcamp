import time
import pandas as pd
from sqlalchemy import create_engine

try:
    import cupy as xp
    xp.cuda.Device(0).compute_capability
    BACKEND = f"CUDA GPU ({xp.cuda.runtime.getDeviceProperties(0)['name'].decode()})"
except Exception:
    import numpy as xp
    BACKEND = "CPU (NumPy Fallback)"

N_SIMULATIONS = 100_000

CORRIDORS = [
    {"Corridor": "China (MPCN) -> Pointe-Noire/Matadi -> Kinshasa", "Market": "DRC West", "Mean_Days": 80, "Std_Days": 7, "Weekly_Demand": 120, "Target_Buffer_Days": 14},
    {"Corridor": "China (MPCN) -> Dar es Salaam -> Lubumbashi", "Market": "DRC South-East", "Mean_Days": 75, "Std_Days": 6, "Weekly_Demand": 95, "Target_Buffer_Days": 14},
    {"Corridor": "China (MPCN) -> Lagos (Apapa/Onne)", "Market": "Nigeria", "Mean_Days": 70, "Std_Days": 8, "Weekly_Demand": 180, "Target_Buffer_Days": 14},
    {"Corridor": "China (MPCN) -> Monrovia", "Market": "Liberia", "Mean_Days": 62, "Std_Days": 4, "Weekly_Demand": 45, "Target_Buffer_Days": 14},
    {"Corridor": "China (MPCN) -> Freetown", "Market": "Sierra Leone", "Mean_Days": 63, "Std_Days": 4, "Weekly_Demand": 50, "Target_Buffer_Days": 14},
]

start = time.perf_counter()
rng = xp.random.default_rng(42)
results = []

for c in CORRIDORS:
    # Simulate 100,000 vessel + port customs lead times (clipped at minimum 45 days)
    sim_days = xp.clip(rng.normal(c["Mean_Days"], c["Std_Days"], N_SIMULATIONS), 45, 130)
    p50_days = float(xp.percentile(sim_days, 50))
    p95_days = float(xp.percentile(sim_days, 95))
    
    # Extra delay beyond expected mean + 14-day buffer
    delay_over_buffer = xp.maximum(0, sim_days - (c["Mean_Days"] + c["Target_Buffer_Days"]))
    stockout_risk_pct = float(xp.mean(delay_over_buffer > 0) * 100)
    recommended_safety_units = int(round(((p95_days - c["Mean_Days"]) / 7.0) * c["Weekly_Demand"]))

    results.append({
        "Corridor": c["Corridor"],
        "Market": c["Market"],
        "Expected_Lead_Days": c["Mean_Days"],
        "P95_Worst_Case_Days": round(p95_days, 1),
        "Stockout_Risk_Pct": round(stockout_risk_pct, 1),
        "Recommended_Safety_Buffer_Units": recommended_safety_units,
        "Compute_Backend": BACKEND,
    })

if "CUDA" in BACKEND:
    xp.cuda.Stream.null.synchronize()

elapsed_ms = (time.perf_counter() - start) * 1000
df_risk = pd.DataFrame(results)

print(f"\nBackend: {BACKEND} | {N_SIMULATIONS:,} scenarios/corridor in {elapsed_ms:.1f} ms\n")
print(df_risk.to_string(index=False))

# Push directly to PostgreSQL for Metabase
eng = create_engine("postgresql+psycopg2://odoo:odoopwd@localhost:5432/metas-traders.odoo.com")
df_risk.to_sql("mopo_corridor_monte_carlo_risk", eng, if_exists="replace", index=False)
print("\nSaved table 'mopo_corridor_monte_carlo_risk' to PostgreSQL for Metabase!")
