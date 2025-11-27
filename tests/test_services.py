import unittest
from unittest.mock import MagicMock, patch
from src.services.gas_service import GasService
from src.services.dex_service import DexService
from src.config import Config

class TestGasService(unittest.TestCase):
    def setUp(self):
        self.mock_provider = MagicMock()
        self.gas_service = GasService(self.mock_provider)

    def test_get_current_gas_info_success(self):
        """Prueba que el servicio calcula bien los Gwei cuando la red responde"""

        mock_block = {'baseFeePerGas': 10 * 10**9} 
        self.mock_provider.eth.get_block.return_value = mock_block
        
        self.mock_provider.from_wei.side_effect = lambda x, u: x / 10**9 if u == 'gwei' else x
        self.mock_provider.to_wei.side_effect = lambda x, u: x * 10**9 if u == 'gwei' else x

        result = self.gas_service.get_current_gas_info()

        self.assertIsNotNone(result)

        self.assertEqual(result['base_fee_gwei'], 10.0)
        self.assertEqual(result['total_fee_gwei'], 12.0)

    def test_estimate_transaction_cost_handles_error(self):
        """Prueba que retorna 0.0 si la red falla"""

        self.mock_provider.eth.get_block.side_effect = Exception("RPC Error")
        
        cost = self.gas_service.estimate_transaction_cost_usd(3000.0, 2)
        
        self.assertEqual(cost, 0.0)

class TestDexService(unittest.TestCase):
    def setUp(self):
        self.mock_provider = MagicMock()
        self.mock_contract = MagicMock()
        self.mock_provider.eth.contract.return_value = self.mock_contract
        
        self.dex_service = DexService(
            self.mock_provider, 
            "0xAddress", 
            [], 
            "TestDex"
        )

    def test_get_price_usdc_success(self):
        """Prueba que el precio se normaliza correctamente (6 decimales)"""

        raw_usdc_return = 3000 * 10**6
        
        self.mock_contract.functions.getAmountsOut.return_value.call.return_value = [0, raw_usdc_return]

        price = self.dex_service.get_price_usdc()

        self.assertEqual(price, 3000.0)

    def test_get_price_handles_exception(self):
        """Prueba que retorna 0.0 si el contrato falla"""
        self.mock_contract.functions.getAmountsOut.side_effect = Exception("Reverted")
        
        price = self.dex_service.get_price_usdc()
        
        self.assertEqual(price, 0.0)

if __name__ == '__main__':
    unittest.main()