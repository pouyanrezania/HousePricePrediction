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
| 16 | `change = price.diff()` | Changes in the index are the target; this is not a forecast of a property's dollar value. |
| 17 | `# Each row represents the month being predicted.` | Documents the reason for the next operation:  |
| 18 | `table = pd.DataFrame(` | Creates a structured pandas table called table to organize features or results. |
| 19 | `    {` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 20 | `        "last_change": change.shift(1),` | The most recent predictor comes from the prior month, not the month being predicted. |
| 21 | `        "quarter": change.shift(1).rolling(3).mean(),` | The most recent predictor comes from the prior month, not the month being predicted. |
| 22 | `        "last_year": change.shift(12),` | Adds the change from the same month one year earlier as a seasonal reference. |
| 23 | `        "month": price.index.month,` | Specifies a named input field, output column, option, or text value used by the surrounding statement. |
| 24 | `        "change": change,` | Specifies a named input field, output column, option, or text value used by the surrounding statement. |
| 25 | `    }` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 26 | `).dropna()` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 27 | `train = table.loc[:"2021"]` | The time-based cutoff keeps 2022 onward out of training. |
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
| 43 | `report = pd.DataFrame(rows, columns=["method", "months", "mae_index_points"])` | The evaluation unit is index points, which must not be described as dollars. |
| 44 | `print(report)` | Prints a check or result so I can inspect what the run produced. |
| 45 | `report.to_csv(` | Exports the report results to CSV so they can be reviewed independently of the code. |
| 46 | `    Path(__file__).with_name("backtest.csv"), index=False, float_format="%.4f"` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 47 | `)` | Closes or separates the multiline expression begun above; it does not run a separate analysis step. |
| 48 | ` ` | Blank line separating logical steps for readability. |


## Notes on interpretation

The code explanations describe the implementation, not proof of model generalization or business impact. Results should be interpreted using the documented data sources, validation approach, and limitations in [README](README.md).
