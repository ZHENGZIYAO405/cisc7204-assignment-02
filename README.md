# Automobile sales dashboard

**ZHENG ZIYAO · CISC7204 Data Science and Data Visualization · Assignment 02**

This portfolio entry presents the Python and Plotly Dash application submitted for Module 05 Final Project Lab 02. It lets readers compare automobile sales and advertising patterns across years and during recession periods in the IBM Skills Network teaching dataset.

## What the dashboard shows

| Report | Controls | Charts |
| --- | --- | --- |
| Yearly Statistics | Choose a year from 1980 to 2023 | Average sales over the full period, monthly totals for the chosen year, sales by vehicle type, and advertising spending by vehicle type |
| Recession Period Statistics | Uses rows marked as recession periods | Average sales by year, sales by vehicle type, advertising shares, and sales grouped by unemployment rate and vehicle type |

The yearly report lists months in calendar order and aggregates monthly sales after filtering by year. The recession view compares recorded sales across unemployment rates and vehicle types. These comparisons are descriptive.

## Run locally

Use Python 3.13 with a virtual environment and install the dependencies from `requirements.txt`.

```bash
python -m pip install -r requirements.txt
python -c "from pathlib import Path; from urllib.request import urlretrieve; p = Path('data'); p.mkdir(exist_ok=True); urlretrieve('https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv', p / 'automobile-sales.csv')"
python automobile_dashboard.py
```

Open the address printed in the terminal, usually `http://127.0.0.1:8057`. Choose each report type and compare two years in the yearly view.

The [IBM Skills Network teaching dataset](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv) contains 2,112 rows for 1980–2023. Its SHA-256 is `f7062232cf9151b3fee795d625b01670d195c7b78d0e99eaf033494525abda0b`. The setup command downloads it directly from its source.

AI assistance was used in preparing the coursework and its public portfolio documentation.

[View Assignment 01 · Housing price analysis](https://github.com/ZHENGZIYAO405/cisc7204-assignment-01)
