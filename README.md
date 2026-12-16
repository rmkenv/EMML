# Machine Learning for Energy Managers: notebooks

Hands-on notebooks that go with the workbook *Machine Learning for Energy Managers*.
Each notebook is one chapter and runs from start to finish on a practice dataset with known answers.

## Setup

```bash
python -m venv mlenergy
source mlenergy/bin/activate        # Windows: mlenergy\Scripts\activate
pip install -r requirements.txt
jupyter lab
```

## Run order

| Notebook | Chapter | Needs | Produces |
| --- | --- | --- | --- |
| 00_make_practice_data | Build the practice dataset | none | data/meter_raw.csv, data/weather.csv |
| 01_cleaning_meter_data | Cleaning meter data | 00 | data/clean.parquet |
| 02_change_point_baselines | Change-point regression | 01 | |
| 03_ml_baselines_for_mv | ML baselines for M&V | 01 | |
| 04_finding_anomalies | Anomaly detection | 01 | data/flagged_days.csv |
| 05_peak_demand_forecasting | Peak demand forecasting | 01 | |
| 06_clustering_load_shapes | Load-shape clustering | 01 | |
| 07_portfolio_benchmarking | Portfolio benchmarking | none | data/portfolio.csv |
| 08_ahu_fault_detection | AHU fault detection | none | data/ahu_trends.csv |
| 09_explaining_and_reporting | Explaining and reporting | 01, 04 | |

After running 04, go back to 03, set `USE_CLEANED_BASELINE = True` and rerun it to see the savings estimate correct itself.

`features.py` is shared by Chapters 3, 4 and 9; keep it in the same folder as the notebooks.

## Using your own data

Replace `data/meter_raw.csv` (columns `timestamp`, `kwh`) and `data/weather.csv` (columns `timestamp`, `temp_f`) with your exports, timestamps in UTC,
and change `TZ` at the top of each notebook to your local time zone. Then run from Chapter 1.
