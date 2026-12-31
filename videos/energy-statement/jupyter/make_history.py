"""Write history.csv: MADE-UP monthly energy history, Jan 2023 to Sept 2026.

Running this again resets history.csv, dropping anything the notebook added.
"""
import calendar
import random

import pandas as pd

random.seed(42)

# share of a year's use falling in each month, Jan..Dec
ELEC_SHAPE = [.11, .095, .09, .08, .07, .065, .065, .065, .075, .087, .095, .103]
GAS_SHAPE = [.17, .15, .13, .085, .045, .025, .02, .02, .03, .07, .115, .14]
ANNUAL = {2023: (4200, 25500), 2024: (3950, 24200), 2025: (3800, 23600), 2026: (3600, 23100)}

# planted oddities for the checks to find
ODD = {("2024-08", "elec"): 0.55, ("2025-02", "gas"): 1.45}

# from month: elec p/kWh, elec p/day, gas p/kWh, gas p/day
TARIFFS = [
    ("2023-01", 34.00, 53.00, 10.30, 29.10),
    ("2023-07", 30.10, 52.97, 7.51, 29.11),
    ("2024-04", 24.50, 60.10, 6.04, 31.43),
    ("2025-04", 27.03, 53.80, 6.99, 32.67),
    ("2026-07", 22.283, 47.336, 6.237, 32.197),
]

rows = []
for year, (elec_year, gas_year) in ANNUAL.items():
    for m in range(1, 13 if year < 2026 else 10):
        month = f"{year}-{m:02d}"
        elec = elec_year * ELEC_SHAPE[m - 1] * random.uniform(.95, 1.05) * ODD.get((month, "elec"), 1)
        gas = gas_year * GAS_SHAPE[m - 1] * random.uniform(.93, 1.07) * ODD.get((month, "gas"), 1)
        _, ep, es, gp, gs = [t for t in TARIFFS if t[0] <= month][-1]
        rows.append(dict(month=month, elec_kwh=round(elec, 1), gas_kwh=round(gas, 1),
                         elec_p_kwh=ep, elec_sc_p_day=es, gas_p_kwh=gp, gas_sc_p_day=gs,
                         source="made up"))

df = pd.DataFrame(rows)

# monthly direct debit: roughly a twelfth of each year's cost
days = df.month.map(lambda s: calendar.monthrange(int(s[:4]), int(s[5:]))[1])
cost = (df.elec_kwh * df.elec_p_kwh + df.gas_kwh * df.gas_p_kwh
        + days * (df.elec_sc_p_day + df.gas_sc_p_day)) / 100 * 1.05
year = df.month.str[:4]
df["payment"] = cost.groupby(year).transform("mean").round(0)
df.loc[df.month >= "2026-07", "payment"] = 214.87

df.to_csv("history.csv", index=False)
print(f"wrote {len(df)} months to history.csv")
