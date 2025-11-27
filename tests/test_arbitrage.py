import unittest
from src.main import analyze_opportunity

class TestArbitrageLogic(unittest.TestCase):
    
    def test_spread_calculation_sushi_cheaper(self):
        """Prueba que detecta oportunidad cuando Sushi es mas barato (Comprar Sushi -> Vender Uni)"""

        price_uni = 3000.0
        price_sushi = 2900.0
        
        spread, target, avg = analyze_opportunity(price_uni, price_sushi)
        
        self.assertEqual(spread, 100.0)
        self.assertEqual(target, "Comprar Sushi -> Vender Uni")
        self.assertEqual(avg, 2950.0)

    def test_spread_calculation_uni_cheaper(self):
        """Prueba que detecta oportunidad cuando Uniswap es mas barato"""

        price_uni = 2950.0
        price_sushi = 3000.0
        
        spread, target, avg = analyze_opportunity(price_uni, price_sushi)
        
        self.assertEqual(spread, 50.0)
        self.assertEqual(target, "Comprar Uni -> Vender Sushi")

if __name__ == '__main__':
    unittest.main()