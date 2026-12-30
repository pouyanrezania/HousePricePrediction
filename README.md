# Atlanta Housing Market | Monthly Price Forecasts

**[Interview walkthrough + line-by-line explanation of the main Python script](INTERVIEW_CODE_WALKTHROUGH.md)**

My question was whether XGBoost could beat a simple estimate of next month's change in Atlanta's home price index.

![Forecasting the Atlanta home price index](results.svg)

**Repeating the previous month's change worked best in this test.** I evaluated the same 36 months for all three methods.

| Method | Mean absolute error in index points |
|---|---:|
| Assume no change | 1.8790 |
| Repeat the previous change | 0.8935 |
| XGBoost | 0.9392 |

## How I set up the test

1. I used the monthly [Atlanta home price index from FRED](https://fred.stlouisfed.org/series/ATXRNSA) for 1991–2024. My script checks for missing months before calculating changes.
2. Taking the difference between consecutive values gave me the change I wanted to predict. I used the previous change, the average of the prior three changes, the change a year earlier and the calendar month.
3. I trained through December 2021. For each month in 2022–2024 I used earlier observations, keeping the fitted model fixed.
4. I compared absolute errors in index points. A difference of 0.0457 points between the best two methods is small. I'd test other periods before choosing a model.

This exercise assumes the previous month's index is available. In practice I would account for publication delays and revisions. The series represents a market index, so these errors cannot be interpreted as dollar errors on individual homes.

## Run

~~~bash
python3 -m pip install -r requirements.txt
python3 house_price_prediction.py
~~~

[Code](house_price_prediction.py) · [Test results](backtest.csv). The script reads FRED series ATXRNSA online. To use a saved CSV, append its path. Use columns observation_date and ATXRNSA. Revisions can change results.

## Earlier project

I kept my [original housing report](House_Price_Prediction_Report.pdf) and [earlier Colab code](https://github.com/pouyanrezania/HousePricePrediction/blob/ce21b2482b109d385a3be940e71e9c2750f8f652/house_price_prediction.py) for context. That version used different inputs. The table above belongs to the new index experiment.

Source: S&P Dow Jones Indices LLC, via Federal Reserve Bank of St. Louis, FRED (ATXRNSA). The source series is retrieved when you run the script.

[More projects by Pouyan Rezania](https://github.com/pouyanrezania)
