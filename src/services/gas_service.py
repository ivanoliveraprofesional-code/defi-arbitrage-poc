import logging
from typing import Optional, Dict
from web3 import Web3
from src.config import Config

class GasService:
    """Servicio encargado de la estimacion de costos de red (Gas Oracle)."""

    def __init__(self, provider: Web3):
        self.w3: Web3 = provider
        self.logger = logging.getLogger("GasService")

    def get_current_gas_info(self) -> Optional[Dict[str, float]]:
        """Obtiene metricas de gas EIP-1559 del ultimo bloque."""
        try:
            latest_block = self.w3.eth.get_block("latest")
            base_fee_wei = latest_block.get('baseFeePerGas', 0)
            
            priority_fee_wei = self.w3.to_wei(Config.DEFAULT_PRIORITY_FEE_GWEI, 'gwei')
            
            total_fee_wei = base_fee_wei + priority_fee_wei
            
            return {
                "base_fee_gwei": float(self.w3.from_wei(base_fee_wei, 'gwei')),
                "total_fee_gwei": float(self.w3.from_wei(total_fee_wei, 'gwei')),
                "total_fee_wei": total_fee_wei
            }
        except Exception as e:
            self.logger.error(f"Fallo al leer gas EIP-1559: {str(e)}")
            return None

    def estimate_transaction_cost_usd(self, eth_price_usd: float, swaps_count: int) -> float:
        """Calcula el costo estimado en USD basado en la configuracion de gas."""
        try:
            gas_info = self.get_current_gas_info()
            if not gas_info:
                return 0.0
            
            total_fee_wei = gas_info['total_fee_wei']
            
            total_gas_limit = Config.ESTIMATED_GAS_PER_SWAP * swaps_count

            total_cost_wei = total_fee_wei * total_gas_limit
            total_cost_eth = float(self.w3.from_wei(total_cost_wei, 'ether'))

            return total_cost_eth * eth_price_usd

        except Exception as e:
            self.logger.error(f"Error calculando costos en USD: {str(e)}")
            return 0.0