# By Mario Quevedo
# Historical Climate Data Analysis Using Open-Meteo API
# Daily precipitation and temperature processing, SQL storage and visualization

# Library

import requests
import pandas as pd
import matplotlib.pyplot as plt
import os
import sqlite3

url = "https://archive-api.open-meteo.com/v1/archive"

# inputs

params = {
    "latitude": 52.52,
    "longitude": 13.41,
    "start_date": "1990-01-01",
    "end_date": "2020-12-31",
    "daily": ["precipitation_sum", "temperature_2m_mean"],
    "timezone": "Europe/Berlin"
}

response = requests.get(url, params=params)
data = response.json()

df = pd.DataFrame({
    "date": data["daily"]["time"],
    "precipitation": data["daily"]["precipitation_sum"],
    "temperature": data["daily"]["temperature_2m_mean"]
})

# Consulta sql

conn = sqlite3.connect("climate.db")
df.to_sql("berlin_climate", conn, if_exists="replace", index=False)
query = """
SELECT 
    strftime('%Y', date) AS year,
    MAX(precipitation) AS max_precip
FROM berlin_climate
GROUP BY year
"""

annual_max_sql = pd.read_sql(query, conn)
print(annual_max_sql)


# Calcular maximos anuales

df["date"] = pd.to_datetime(df["date"])
df["year"] = df["date"].dt.year
annual_max = df.groupby("year")["precipitation"].max()
# annual_max.plot()
# plt.show()

# Calcular maximos mensuales

df["month"] = df["date"].dt.month
monthly_max = df.groupby("month")["precipitation"].max()

monthly_max.index = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]
# monthly_max.plot(kind="bar")
# plt.show()

# Calcular temperatura

monthly_temp = df.groupby("month")["temperature"].mean()

# Grafico

fig, ax = plt.subplots(2, 1, figsize=(10, 8))

# -------------------------
# Maximos anuales
# -------------------------

annual_max.plot(ax=ax[0])

ax[0].set_title("Annual Maximum Daily Precipitation")
ax[0].set_xlabel("Year")
ax[0].set_ylabel("Precipitation (mm)")

# -------------------------
# Maximos mensuales
# -------------------------

ax2 = ax[1].twinx()

monthly_max.plot(kind="bar", ax=ax[1])

monthly_temp.plot(ax=ax2, color="red")

ax[1].set_title("Monthly Maximum Precipitation and Mean Temperature")

ax[1].set_xlabel("Month")
ax[1].set_ylabel("Precipitation (mm)")

ax2.set_ylabel("Temperature (°C)")

# -------------------------

plt.tight_layout()

plt.show()

# Exportar datos

os.makedirs("outputs2", exist_ok=True)

annual_df = pd.DataFrame({
    "Year": annual_max.index,
    "Berlin": annual_max.values
})

annual_df.to_excel("outputs2/annual_max.xlsx", index=False)

monthly_df = pd.DataFrame({
    "Month": monthly_max.index,
    "Max_Precipitation": monthly_max.values,
    "Mean_Temperature": monthly_temp.values
})

monthly_df.to_excel("outputs2/monthly_data.xlsx", index=False)
fig.savefig("outputs2/hydro_analysis.png", dpi=300, bbox_inches="tight")
