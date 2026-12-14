from abc import ABC, abstractmethod

class Stock:

    """Represents a stock's trading data on a specific data"""

    def __init__(self, ticker: str, date: str, sector: str, open_price: float, close_price: float, volume: int) -> None:
        """Initalizes a stock with it's ticker, date, prices and trading volume"""
        self.ticker = ticker
        self.date = date
        self.open_price = open_price
        self.close_price = close_price
        self.volume = volume
        self.sector = sector
    
    def price_change(self) -> float:
        """Returns the difference between closing and opening prices"""
        return self.close_price - self.open_price

    def percent_change(self) -> float:
        """Returns the daily price change as a percent"""
        return self.price_change() / self.open_price * 100
    
    def __eq__(self, other):
        """Checks if 2 stocks have equal daily returns"""
        if not isinstance(other, Stock):
            return NotImplemented
        return self.percent_change() == other.percent_change()
    
    def __lt__(self, other):
        """Checks if this stock has a lower return"""
        if not isinstance(other, Stock):
            return NotImplemented
        return self.percent_change() < other.percent_change()
    
    @staticmethod
    def has_gain(open_price, close_price) -> bool:
        """Checks whether a stock increased in price."""
        return close_price > open_price

    @classmethod
    def from_row(cls, row):
        """Creates a stock object from a dataset row."""
        return cls(row["Symbol"], row["Date"], row["GICS Sector"], row["Open"],
                   row["Close"], row["Volume"])

class ReturnAnalysis(ABC):
    """Interface for calculating stock returns"""

    @abstractmethod
    def calculate_return(self) -> float:
        """Calculates a stock's return"""
        pass

class RiskAnalysis(ABC):
    """Interface for calculating stock risk measures"""

    @abstractmethod
    def calculate_risk(self) -> float:
        """Calculates a stock's risk measure"""
        pass

class ReturnStock(Stock, ReturnAnalysis):
    """Analyzes a stock's returns"""

    def __init__(self, ticker, date, sector, open_price, close_price, volume):
        super().__init__(ticker, date, sector, open_price, close_price, volume)

    @property
    def daily_return(self):
        """Calculates the percentage change during the day"""
        return self.percent_change()
    
    def calculate_return(self) -> float:
        """Returns the daily percentage return."""
        return self.daily_return
    
class RiskStock(Stock, RiskAnalysis):
    """Analyzes a stock's daily price movement"""

    def __init__(self, ticker, date, sector, open_price, close_price, volume):
        super().__init__(ticker, date, sector, open_price, close_price, volume)

    @property
    def absolute_change(self):
        """Calculates the magnitude of a price change"""
        return abs(self.price_change())
    
    def calculate_risk(self) -> float:
        """Returns the absolute daily price change."""
        return self.absolute_change
    
class StockCollection:
    """Stores stocks and allows iteration"""
    
    def __init__(self, stocks):
        self.stocks = stocks
        
    def __iter__(self):
        """Returns an iterator over the stocks"""
        return iter(self.stocks)
    
    
