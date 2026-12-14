# S&P 500 Stock Analysis

A Python project analyzing historical S&P 500 stock data using statistical analysis and object-oriented programming (OOP). The project explores stock price movements, trading volume, sector distributions, and relationships between financial variables.

## Features

Data Analysis
- Calculates descriptive statistics, including mean, median, variance, minimum, and maximum.
- Examines stock prices, trading volume, and missing values.
- Analyzes stock distributions across GICS sectors.
- Explores the correlation between trading volume and daily returns.

Object-Oriented Programming
- `Stock`: Represents individual stock observations and calculates price changes and percentage returns.
- `ReturnStock`: Extends the Stock class to analyze intraday returns.
- `RiskStock`: Examines the magnitude of daily price movements.
- `StockCollection`: Implements iteration over multiple stock objects.
- Implements comparison methods, abstract classes, and static/class methods.

Testing
- Uses Python's built-in `unittest` framework to verify stock calculations and class functionality.

## Technologies

- Python
- pandas
- Object-Oriented Programming (OOP)
- unittest
- Git / GitHub

## Project Structure

```text
sp500-stock-analysis/
├── data/
│   └── sp500_sample.csv
├── src/
│   ├── stock.py
│   ├── main.py
│   └── analysis.py
├── tests/
│   └── test_stock.py
├── requirements.txt
└── README.md
```

## Getting Started

Clone the repository and install the required dependencies:

```bash
git clone https://github.com/YOUR-USERNAME/sp500-stock-analysis.git
cd sp500-stock-analysis
python3 -m pip install -r requirements.txt
```

Run the stock analysis program:

```bash
python3 src/main.py
```

Run the statistical analysis:

```bash
python3 src/analysis.py
```

Run unit tests:

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## Dataset

The project uses a sample of historical S&P 500 stock market observations, including ticker symbols, GICS sectors, opening and closing prices, daily highs and lows, and trading volumes.

The dataset supports exploration of stock performance and differences across market sectors.

Dataset: https://www.kaggle.com/datasets/darkmatternet/s-and-p-500-stocks-25-years-of-data-updated-daily


## Project Background

Developed as part of CS 2100 at Northeastern University, this project applies Python programming, data analysis, software testing, and object-oriented design to a real-world financial dataset.