# Project and Code Explain Step by Step

This document describes the project workflow and explains the code in the repository. Line numbers refer to the linked source files. For multiline statements, the explanation should be read together with the surrounding lines.

## Project overview

I used a monthly Atlanta house-price index, built lagged changes, trained XGBoost on earlier years and compared its later-period error with two simple baselines.

## Main technical decision

The target is a change in an index, not a dollar home price. I used past changes only and reported MAE in index points.

## Project workflow

1. Load the Atlanta monthly house-price index from FRED or a local CSV.
2. Sort by month, check for missing values and verify the expected monthly date sequence.
3. Compute monthly index changes instead of predicting a dollar home price.
4. Build last-month change, three-month lagged mean, last-year change and calendar month as inputs.
5. Fit XGBoost on observations through 2021 and evaluate on 2022 onward.
6. Compare MAE in index points with no-change and repeat-last-change baselines.

## Key code decisions

- `price.diff()`: Changes in the index are the target; this is not a forecast of a property's dollar value.
- `change.shift(1)`: The most recent predictor comes from the prior month, not the month being predicted.
- `change.shift(1).rolling(3).mean()`: The three-month average uses already-observed monthly changes only.
- `change.shift(12)`: Adds the change from the same month one year earlier as a seasonal reference.
- `train = table.loc[:"2021"]`: The time-based cutoff keeps 2022 onward out of training.
- `mae_index_points`: The evaluation unit is index points, which must not be described as dollars.

## Main source file: `house_price_prediction.py`

The table follows the source file in order and keeps the original line numbers. Empty lines and closing punctuation are omitted; read multiline expressions together.

| Line | Code | What it does and why I used it |
|---:|---|---|
| 1 | `"""Backtest next month's change in Atlanta's home price index."""` | States the purpose of this script or function for readers of the source. |
| 3 | `from pathlib import Path` | Makes Path available from pathlib for the operations in this script. |
| 4 | `import sys` | Makes sys available from the installed Python package for the operations in this script. |
| 5 | `import pandas as pd` | Makes pandas as pd available from the installed Python package for the operations in this script. |
| 6 | `from sklearn.metrics import mean_absolute_error` | Makes mean_absolute_error available from sklearn.metrics for the operations in this script. |
| 7 | `from xgboost import XGBRegressor` | Makes XGBRegressor available from xgboost for the operations in this script. |
| 9 | `source = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=ATXRNSA"` | Selects the Atlanta house-price index series rather than individual property sale prices. |
| 10 | `data = pd.read_csv(` | Reads the selected CSV columns into a pandas table, keeping source loading separate from transformations. |
| 11 | `    sys.argv[1] if len(sys.argv) &gt; 1 else source, parse_dates=["observation_date"]` | Executes or configures sys.argv[1] if len(sys.argv) > 1 else source, parse_dates=["observation_date"] within the current processing step. |
| 13 | `price = data.set_index("observation_date").ATXRNSA.sort_index().loc["1991":"2024"]` | Selects the Atlanta house-price index series rather than individual property sale prices. |
| 14 | `assert price.index.equals(pd.date_range("1991-01-01", "2024-12-01", freq="MS"))` | Fails early if price.index.equals(pd.date_range("1991-01-01", "2024-12-01", freq="MS")) is false, preventing an unexpected input from silently reaching the report. |
| 15 | `assert price.notna().all()` | Fails early if price.notna().all() is false, preventing an unexpected input from silently reaching the report. |
| 16 | `change = price.diff()` | Defines the prediction target as the month-to-month change in the index. |
| 17 | `# Each row represents the month being predicted.` | Each row represents the month being predicted. This documents the choice immediately below. |
| 18 | `table = pd.DataFrame(` | Constructs a table of intermediate features or reported results. |
| 19 | `    {` | Executes or configures { within the current processing step. |
| 20 | `        "last_change": change.shift(1),` | Uses the previous month's change, which is known before the current month. |
| 21 | `        "quarter": change.shift(1).rolling(3).mean(),` | Uses the previous month's change, which is known before the current month. |
| 22 | `        "last_year": change.shift(12),` | Uses the change from 12 months earlier to capture a seasonal reference. |
| 23 | `        "month": price.index.month,` | Specifies "month": price.index.month as an input field, configuration value, or output label for the surrounding statement. |
| 24 | `        "change": change,` | Specifies "change": change as an input field, configuration value, or output label for the surrounding statement. |
| 26 | `).dropna()` | Removes rows with missing required fields before fitting or evaluation. |
| 27 | `train = table.loc[:"2021"]` | Trains on observations through 2021, leaving later years for evaluation. |
| 28 | `test = table.loc["2022":]` | Reserves 2022 onward as the out-of-time test period. |
| 29 | `x = ["last_change", "quarter", "last_year", "month"]` | Stores ["last_change", "quarter", "last_year", "month"] in x; this value is used by the following analysis step. |
| 30 | `model = XGBRegressor(` | Stores XGBRegressor( in model; this value is used by the following analysis step. |
| 31 | `    n_estimators=100, max_depth=2, learning_rate=0.05, random_state=42, n_jobs=1` | Stores 100, max_depth=2, learning_rate=0.05, random_state=42, n_jobs=1 in n_estimators; this value is used by the following analysis step. |
| 33 | `model.fit(train[x], train.change)` | Fits the model using the explicitly supplied training features and targets. |
| 34 | `predictions = {` | Stores { in predictions; this value is used by the following analysis step. |
| 35 | `    "no_change": test.change * 0,` | A zero-change baseline tests whether the model improves on assuming the index stays flat. |
| 36 | `    "repeat_change": test.last_change,` | A naive baseline assumes next month's change equals the previous month's. |
| 37 | `    "xgboost": model.predict(test[x]),` | Generates predictions on the supplied feature rows for later error measurement. |
| 39 | `rows = []` | Stores [] in rows; this value is used by the following analysis step. |
| 40 | `for method, estimate in predictions.items():` | Repeats the following operation for each method, estimate taken from predictions.items(). |
| 41 | `    error = mean_absolute_error(test.change, estimate)` | Stores mean_absolute_error(test.change, estimate) in error; this value is used by the following analysis step. |
| 42 | `    rows.append([method, len(test), error])` | Executes or configures rows.append([method, len(test), error]) within the current processing step. |
| 43 | `report = pd.DataFrame(rows, columns=["method", "months", "mae_index_points"])` | Reports errors in index points, not dollars. |
| 44 | `print(report)` | Executes or configures print(report) within the current processing step. |
| 45 | `report.to_csv(` | Exports the resulting table as CSV so the calculation can be checked independently. |
| 46 | `    Path(__file__).with_name("backtest.csv"), index=False, float_format="%.4f"` | Executes or configures Path(__file__).with_name("backtest.csv"), index=False, float_format="%.4f" within the current processing step. |


## Notes on interpretation

The code explanations describe the implementation, not proof of model generalization or business impact. Results should be interpreted using the documented data sources, validation approach, and limitations in [README](README.md).
