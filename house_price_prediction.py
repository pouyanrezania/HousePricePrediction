"""Backtest next month's change in Atlanta's home price index."""

from pathlib import Path
import sys
import pandas as pd
from sklearn.metrics import mean_absolute_error
from xgboost import XGBRegressor

source = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=ATXRNSA"
data = pd.read_csv(
    sys.argv[1] if len(sys.argv) > 1 else source, parse_dates=["observation_date"]
)
price = data.set_index("observation_date").ATXRNSA.sort_index().loc["1991":"2024"]
assert price.index.equals(pd.date_range("1991-01-01", "2024-12-01", freq="MS"))
assert price.notna().all()
# Predict a change in index points.
change = price.diff()
# Each row represents the month being predicted.
table = pd.DataFrame(
    {
        "last_change": change.shift(1),
        "quarter": change.shift(1).rolling(3).mean(),
        "last_year": change.shift(12),
        "month": price.index.month,
        "change": change,
    }
).dropna()
train = table.loc[:"2021"]
test = table.loc["2022":]
x = ["last_change", "quarter", "last_year", "month"]
model = XGBRegressor(
    n_estimators=100, max_depth=2, learning_rate=0.05, random_state=42, n_jobs=1
)
model.fit(train[x], train.change)
predictions = {
    "no_change": pd.Series(0.0, index=test.index),
    "repeat_change": test.last_change,
    "xgboost": model.predict(test[x]),
}
rows = []
for method, estimate in predictions.items():
    error = mean_absolute_error(test.change, estimate)
    rows.append([method, len(test), error])
report = pd.DataFrame(rows, columns=["method", "months", "mae_index_points"])
print(report)
report.to_csv(
    Path(__file__).with_name("backtest.csv"), index=False, float_format="%.4f"
)
