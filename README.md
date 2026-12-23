# Applied Data Science Capstone — SpaceX Falcon 9 First-Stage Landing Prediction

End-to-end data science capstone predicting whether the SpaceX Falcon 9 first-stage booster will land successfully using pre-launch public data (June 2010 – November 2020).

## Project Highlights
- **Dataset:** 90 single-core Falcon 9 launches (`66.7%` overall landing success rate; `60` successes, `30` failures/no-attempt).
- **Yearly Trend:** Recovery success grew from **0% (2010–2013)** to **90% (2019)** and **84% (2020)**.
- **Best Launch Site (Dash dataset):** `KSC LC-39A` accounted for **41.7%** of all successful landings with a **76.9%** success rate.
- **ML Results (`GridSearchCV`, `cv=10`, 80/20 split):**
  | Model | 10-Fold CV Accuracy | Test Accuracy (n=18) | F1-Score | ROC-AUC |
  | :--- | :---: | :---: | :---: | :---: |
  | Logistic Regression | 84.64% | 83.33% | 0.8889 | 0.8889 |
  | SVM (`sigmoid`) | 84.82% | 83.33% | 0.8889 | **0.9583** |
  | **Decision Tree** | **87.68%** | 83.33% | 0.8889 | 0.7361 |
  | KNN (`k=10, p=1`) | 84.82% | 83.33% | 0.8889 | 0.8958 |

## Repository Structure
- `01_spacex_data_collection_api.ipynb` — SpaceX API JSON ingestion, filtering, and imputation.
- `02_spacex_webscraping.ipynb` — Wikipedia launch history web scraping with `BeautifulSoup`.
- `03_spacex_data_wrangling.ipynb` — Missing value audit, outcome taxonomy, and binary `Class` label creation.
- `04_spacex_eda_sql.ipynb` — 10 SQLite analytical queries on `Spacex.csv` (101 launch records).
- `05_spacex_eda_visualization.ipynb` — 6 Matplotlib/Seaborn EDA charts and one-hot encoding (83 features).
- `06_spacex_folium_map.ipynb` — Geospatial launch-site map and `CCAFS SLC-40` Haversine proximity analysis.
- `07_spacex_dash_app.py` — Interactive Plotly Dash dashboard (launch-site dropdown, payload slider, pie/scatter charts).
- `08_spacex_predictive_analysis.ipynb` — Hyperparameter tuning, evaluation metrics, bar chart, and confusion matrix.
- `Data Science Capstone Project Report.pdf` — Final 39-slide presentation report.

## Running Locally
```bash
pip install -r requirements.txt
python 07_spacex_dash_app.py
```

## Author
**Promise Udenkwor** — [github.com/promisetochi](https://github.com/promisetochi)
