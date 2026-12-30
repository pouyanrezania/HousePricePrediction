# Atlanta Housing | Testing a Monthly Price Index Forecast

## How I would explain it in an interview

**What was I predicting?** A change in the Atlanta market index. If the index goes from 300 to 302, my target is two points. I couldn't use that result to price a particular house.

**What did I use as a starting point?** I checked the monthly dates in the [FRED series](https://fred.stlouisfed.org/series/ATXRNSA) and took differences between consecutive months. I made two simple guesses, zero change and a repeat of last month's change.

**Where did the model fit in?** I trained XGBoost through 2021. I gave it the most recent change, the recent average, the change a year ago and the month. Then I kept the model fixed and scored one month at a time through 2024.

**What would I use?** Repeating the last change missed by 0.8935 points on average. XGBoost missed by 0.9392. I'd keep the simple estimate for now. Before a real rollout I'd repeat the test with the releases that were actually available on each forecast date. This file contains revised history.

## A closer look at the code

- `price.diff()`: Changes in the index are the target. this is not a forecast of a property's dollar value.
- `change.shift(1)`: The most recent predictor comes from the prior month, not the month being predicted.
- `change.shift(1).rolling(3).mean()`: The three-month average uses already-observed monthly changes only.
- `change.shift(12)`: Adds the change from the same month one year earlier as a seasonal reference.
- `train = table.loc[:"2021"]`: The time-based cutoff keeps 2022 onward out of training.
- `mae_index_points`: The evaluation unit is index points, which must not be described as dollars.

[Full line-by-line reference for the earlier version](https://github.com/pouyanrezania/HousePricePrediction/blob/a5d47bda8dd290a375dc36c2bc15904c7aef76f5/step%20by%20step.md) · [Back to the project](README.md)
