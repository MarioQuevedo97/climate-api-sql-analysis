### Climate Data Analysis Using Python API and SQL

# Description

This project retrieves and analyzes historical climate data using the Open-Meteo API. Daily precipitation and temperature records are processed using Python, stored in a SQLite database, analyzed with SQL queries, and visualized through graphs.

# Input Data

The input data is downloaded automatically from the Open-Meteo API. The example case uses historical climate records from Berlin, Germany, from 1990 to 2020.

# Analysis

The following analyses are performed:

Annual maximum daily precipitation
Monthly maximum daily precipitation
Monthly mean temperature
SQL queries on the climate database
Output

# The script generates:

climate.db: SQLite database containing historical climate data
annual_max.xlsx: Annual maximum precipitation values
monthly_data.xlsx: Monthly precipitation and temperature statistics
hydro_analysis.png: Climate analysis graphs

# Libraries

requests
pandas
matplotlib
sqlite3
openpyxl

# Execute:

python climate_api.py