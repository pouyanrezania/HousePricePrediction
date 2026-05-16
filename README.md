# House Price Prediction Using Machine Learning

This project predicts house price changes in the Atlanta-Marietta area using Zillow home value data and mortgage rate data.

## Project Goal

The goal of this project is to compare different machine learning models for house price prediction and find which model gives the lowest prediction error.

## Dataset

The project uses:

- Zillow home value data
- Mortgage rate data from FRED
- Time-series housing data with lag features

## Models Used

- Linear Regression
- Ridge Regression
- Lasso Regression
- Random Forest
- XGBoost
- Neural Network / MLP
- LSTM

## Main Result

The best model was XGBoost after using target transformation to predict price changes instead of absolute prices.

Best result:

- XGBoost MAE: about $1,166
- XGBoost RMSE: about $1,797

## Skills Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- XGBoost
- Feature Engineering
- Time-Series Preprocessing
- Model Evaluation

## How to Run

1. Upload the dataset files into Google Colab:
   - `zillow home value.xlsx`
   - `multivariate time.csv`
   - `MORTGAGE.csv`

2. Run:

```python
python house_price_prediction.py
```

Or open the code in Google Colab and run each cell.

## Files

- `house_price_prediction.py` - main project code
- `House_Price_Prediction_Report.pdf` - final project report
- `requirements.txt` - Python libraries
- `.gitignore` - files to ignore in GitHub
