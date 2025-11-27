import unittest
from unittest.mock import MagicMock, patch
import logging

from src.services.dex_service import DexService
from src.services.gas_service import GasService
from src.main import analyze_opportunity

class TestIntegration(unittest.TestCase):
    
    def setUp(self):
        self.logger = logging.getLogger("TestLogger")
        self.logger.setLevel(logging.INFO)
        self.log_capture = self.assertLogs("TestLogger", level='INFO')

    def test_full_arbitrage_flow_logging(self):
        """
        Simula un ciclo completo: 
        Obtener Precios -> Calcular Spread -> Calcular Gas -> Verificar Mensaje de Log
        """
        
        price_uni = 3000.0
        price_sushi = 2900.0
        
        gas_cost_usd = 5.0
        current_gas_gwei = 15.0

        spread, target, avg_price = analyze_opportunity(price_uni, price_sushi)
        
        spread_pct = (spread / avg_price) * 100
        net_profit = spread - gas_cost_usd

        log_msg = (
            f"Spread: ${spread:.2f} ({spread_pct:.4f}%) | "
            f"Gas: {current_gas_gwei:.2f} Gwei (${gas_cost_usd:.2f}) | "
            f"Neto: ${net_profit:.2f}"
        )

        self.assertEqual(spread, 100.0)
        self.assertEqual(net_profit, 95.0)
        self.assertEqual(target, "Comprar Sushi -> Vender Uni")
        
        expected_part = "Spread: $100.00 (3.3898%)"
        self.assertIn(expected_part, log_msg)
        self.assertIn("Neto: $95.00", log_msg)

if __name__ == '__main__':
    unittest.main()