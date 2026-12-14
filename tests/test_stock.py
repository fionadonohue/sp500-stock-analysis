
import unittest
from src.stock import Stock, ReturnStock, RiskStock


class TestStock(unittest.TestCase):
    """Tests the Stock class."""

    def test_price_change(self):
        """Checks that the price change is calculated correctly"""
        stock = Stock("MMM", "2021-09-16", "Industrials",
                      129.24, 128.19, 3054106)
        self.assertAlmostEqual(stock.price_change(), -1.05)

    def test_percent_change(self):
        """Checks that the percentage change is calculated correctly"""
        stock = Stock("MMM", "2021-09-16", "Industrials",
                      100.0, 110.0, 3054106)
        self.assertAlmostEqual(stock.percent_change(), 10.0)



    def test_daily_returns(self):
        """Tests the daily_return property"""
        stock = ReturnStock("MMM", "2021-09-16", "Industrials", 100.0, 110.0, 3054106)
        self.assertAlmostEqual(stock.daily_return, 10.0)

    def test_absolute_change(self):
        """Tests the absolute_change property"""
        stock = RiskStock("MMM", "2021-09-16", "Industrials", 110.0, 100.0, 3054106)
        self.assertAlmostEqual(stock.absolute_change, 10.0)


if __name__ == "__main__":
    unittest.main()
