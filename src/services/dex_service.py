import logging
from web3 import Web3
from web3.contract import Contract
from src.config import Config

class DexService:
    """Servicio encargado de la interaccion con Routers DEX (Uniswap/Sushi)."""

    def __init__(self, provider: Web3, router_address: str, abi: list, name: str):
        self.w3: Web3 = provider
        self.contract: Contract = self.w3.eth.contract(address=router_address, abi=abi)
        self.name: str = name
        self.logger = logging.getLogger(f"DexService-{name}")

    def get_price_usdc(self) -> float:
        """
        Consulta el precio de salida de la cantidad configurada de WETH en USDC.
        """

        amount_in_wei = self.w3.to_wei(Config.TRADING_AMOUNT_ETH, 'ether')
        path = [Config.WETH_ADDRESS, Config.USDC_ADDRESS]

        try:
            amounts_out = self.contract.functions.getAmountsOut(amount_in_wei, path).call()
            
            usdc_amount_raw = amounts_out[1]
            
            return usdc_amount_raw / (10 ** Config.DECIMALS_USDC)

        except Exception as e:
            self.logger.error(f"Error obteniendo precio en {self.name}: {str(e)}")
            return 0.0