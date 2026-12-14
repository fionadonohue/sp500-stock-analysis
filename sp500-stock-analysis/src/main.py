import pandas as pd
from pathlib import Path
from stock import Stock, ReturnStock, RiskStock, StockCollection

def main():
    """Loads stock data and demonstrate all three classes"""

    csv_path = Path(__file__).resolve().parent.parent / "data" / "sp500_sample.csv"
    df = pd.read_csv(csv_path)
    row = df.iloc[0]

    stock_data = (
        row["Symbol"], row["Date"], row["GICS Sector"],
        row["Open"], row["Close"], row["Volume"]
    )

    stock = Stock(*stock_data)
    return_stock = ReturnStock(*stock_data)
    risk_stock = RiskStock(*stock_data)

    print("Stock:", stock.ticker)
    print("Sector:", stock.sector)
    print("Price change:", stock.price_change())
    print("Intraday return (%):", return_stock.daily_return)
    print("Absolute price change:", risk_stock.absolute_change)

    # check in 5
    collection = StockCollection([stock, return_stock, risk_stock])

    for item in collection:
        print(item.ticker)
        
    other_stock = Stock.from_row(df.iloc[1])
    print("First stock has lower return:", stock < other_stock)

    collection = StockCollection([stock, return_stock, risk_stock])
    for item in collection:
        print("Stock in collection:", item.ticker)

    print("Calculated return:", return_stock.calculate_return())
    print("Calculated movement:", risk_stock.calculate_risk())

    print("Price increased:", Stock.has_gain(100, 110))
    
if __name__ == "__main__":
    main()
