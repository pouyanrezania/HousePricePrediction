# Project and Code Explain Step by Step

This document describes the project workflow and explains the code in the repository. Line numbers refer to the linked source files. For multiline statements, the explanation should be read together with the surrounding lines.

## Project overview

I used a monthly Atlanta house-price index, built lagged changes, trained XGBoost on earlier years and compared its later-period error with two simple baselines.

## Main technical decision

The target is a change in an index, not a dollar home price. I used past changes only and reported MAE in index points.

## Project workflow

1. Define the question and identify the required source fields.
2. Inspect and prepare the data, including missing values, keys, and time fields.
3. Build the relevant features, summaries, or model inputs.
4. Compare methods or validate the outputs against a suitable reference.
5. Review results, limitations, and possible sources of error.
6. Save the outputs and document how the analysis can be reproduced.

## Main source file: `house_price_prediction.py`

The table follows the actual file **line by line**, including imports, comments and lines that continue a longer expression. For multiline Python statements, read adjacent rows together. Explanations describe what the code does and why that operation belongs in the analysis.

| Line | Code | What it does and why I used it |
|---:|---|---|
| 1 | `"""Backtest next month's change in Atlanta's home price index."""` | Module or function description, included to explain the purpose of this code. |
| 2 | ` ` | Blank line separating logical steps for readability. |
| 3 | `from pathlib import Path` | Imports Path from pathlib so this script can use those functions or models. |
| 4 | `import sys` | Imports sys for the data-processing or program operations used below. |
| 5 | `import pandas as pd` | Imports pandas as pd for the data-processing or program operations used below. |
| 6 | `from sklearn.metrics import mean_absolute_error` | Imports mean_absolute_error from sklearn.metrics so this script can use those functions or models. |
| 7 | `from xgboost import XGBRegressor` | Imports XGBRegressor from xgboost so this script can use those functions or models. |
| 8 | ` ` | Blank line separating logical steps for readability. |
| 9 | `source = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=ATXRNSA"` | Assigns the expression "https://fred.stlouisfed.org/graph/fredgraph.csv?id=ATXRNSA" to source; this prepares a value used by the next analysis step. |
| 10 | `data = pd.read_csv(` | Reads the specified CSV into data for analysis. |
| 11 | `    sys.argv[1] if len(sys.argv) &gt; 1 else source, parse_dates=["observation_date"]` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 12 | `)` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 13 | `price = data.set_index("observation_date").ATXRNSA.sort_index().loc["1991":"2024"]` | Assigns the expression data.set_index("observation_date").ATXRNSA.sort_index().loc["1991":"2024"] to price; this prepares a value used by the next analysis step. |
| 14 | `assert price.index.equals(pd.date_range("1991-01-01", "2024-12-01", freq="MS"))` | Checks price.index.equals(pd.date_range("1991-01-01", "2024-12-01", freq="MS")) to catch an unexpected data or pipeline condition early. |
| 15 | `assert price.notna().all()` | Checks price.notna().all() to catch an unexpected data or pipeline condition early. |
| 16 | `change = price.diff()` | Assigns the expression price.diff() to change; this prepares a value used by the next analysis step. |
| 17 | `# Each row represents the month being predicted.` | Documents the reason for the next operation:  |
| 18 | `table = pd.DataFrame(` | Creates a structured pandas table called table to organize features or results. |
| 19 | `    {` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 20 | `        "last_change": change.shift(1),` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 21 | `        "quarter": change.shift(1).rolling(3).mean(),` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 22 | `        "last_year": change.shift(12),` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 23 | `        "month": price.index.month,` | Specifies a named input field, output column, option, or text value used by the surrounding statement. |
| 24 | `        "change": change,` | Specifies a named input field, output column, option, or text value used by the surrounding statement. |
| 25 | `    }` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 26 | `).dropna()` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 27 | `train = table.loc[:"2021"]` | Assigns the expression table.loc[:"2021"] to train; this prepares a value used by the next analysis step. |
| 28 | `test = table.loc["2022":]` | Assigns the expression table.loc["2022":] to test; this prepares a value used by the next analysis step. |
| 29 | `x = ["last_change", "quarter", "last_year", "month"]` | Assigns the expression ["last_change", "quarter", "last_year", "month"] to x; this prepares a value used by the next analysis step. |
| 30 | `model = XGBRegressor(` | Assigns the expression XGBRegressor( to model; this prepares a value used by the next analysis step. |
| 31 | `    n_estimators=100, max_depth=2, learning_rate=0.05, random_state=42, n_jobs=1` | Assigns the expression 100, max_depth=2, learning_rate=0.05, random_state=42, n_jobs=1 to n_estimators; this prepares a value used by the next analysis step. |
| 32 | `)` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 33 | `model.fit(train[x], train.change)` | Fits model on the specified training inputs and labels; this is the learning step. |
| 34 | `predictions = {` | Assigns the expression { to predictions; this prepares a value used by the next analysis step. |
| 35 | `    "no_change": test.change * 0,` | Specifies a named input field, output column, option, or text value used by the surrounding statement. |
| 36 | `    "repeat_change": test.last_change,` | Specifies a named input field, output column, option, or text value used by the surrounding statement. |
| 37 | `    "xgboost": model.predict(test[x]),` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 38 | `}` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 39 | `rows = []` | Assigns the expression [] to rows; this prepares a value used by the next analysis step. |
| 40 | `for method, estimate in predictions.items():` | Loops over predictions.items(), assigning each item to method, estimate so the same operation runs for every item. |
| 41 | `    error = mean_absolute_error(test.change, estimate)` | Assigns the expression mean_absolute_error(test.change, estimate) to error; this prepares a value used by the next analysis step. |
| 42 | `    rows.append([method, len(test), error])` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 43 | `report = pd.DataFrame(rows, columns=["method", "months", "mae_index_points"])` | Creates a structured pandas table called report to organize features or results. |
| 44 | `print(report)` | Prints a check or result so I can inspect what the run produced. |
| 45 | `report.to_csv(` | Exports the report results to CSV so they can be reviewed independently of the code. |
| 46 | `    Path(__file__).with_name("backtest.csv"), index=False, float_format="%.4f"` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 47 | `)` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 48 | ` ` | Blank line separating logical steps for readability. |


## Notes on interpretation

The code explanations describe the implementation, not proof of model generalization or business impact. Results should be interpreted using the documented data sources, validation approach, and limitations in [README](README.md).
