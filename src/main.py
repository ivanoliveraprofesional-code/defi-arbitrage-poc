import time
import logging
from typing import Tuple
from src.config import Config
from src.abis import UNISWAP_V2_ROUTER_ABI
from src.services.dex_service import DexService
from src.services.gas_service import GasService

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - [%(levelname)s] - %(name)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

setup_logging()
logger = logging.getLogger("ArbitrageBot")

def analyze_opportunity(price_a: float, price_b: float) -> Tuple[float, str, float]:
    """Calcula el spread, la direccion y el precio promedio."""
    avg_price = (price_a + price_b) / 2
    
    if price_a > price_b:
        spread = price_a - price_b
        target = "Comprar Sushi -> Vender Uni"
    else:
        spread = price_b - price_a
        target = "Comprar Uni -> Vender Sushi"
        
    return spread, target, avg_price

def run_bot():
    if not Config.PROVIDER.is_connected():
        logger.critical("Error Fatal: No hay conexion con el nodo Ethereum RPC.")
        return

    current_block = Config.PROVIDER.eth.block_number
    logger.info(f"Sistema Iniciado. Conectado a Ethereum Mainnet. Bloque: {current_block}")

    uniswap = DexService(Config.PROVIDER, Config.UNISWAP_V2_ROUTER, UNISWAP_V2_ROUTER_ABI, "Uniswap")
    sushiswap = DexService(Config.PROVIDER, Config.SUSHISWAP_ROUTER, UNISWAP_V2_ROUTER_ABI, "SushiSwap")
    gas_service = GasService(Config.PROVIDER)

    logger.info("Monitoreando pares WETH/USDC en tiempo real...")

    while True:
        try:
            price_uni = uniswap.get_price_usdc()
            price_sushi = sushiswap.get_price_usdc()

            if price_uni == 0 or price_sushi == 0:
                logger.warning("Datos incompletos de DEX. Saltando ciclo...")
                time.sleep(Config.POLL_INTERVAL_SECONDS)
                continue

            spread, target, avg_eth_price = analyze_opportunity(price_uni, price_sushi)
            
            spread_pct = (spread / avg_eth_price) * Config.PERCENTAGE_MULTIPLIER

            gas_info = gas_service.get_current_gas_info()
            current_gas_gwei = gas_info['total_fee_gwei'] if gas_info else 0
            
            total_gas_cost_usd = gas_service.estimate_transaction_cost_usd(
                avg_eth_price, 
                swaps_count=Config.SWAPS_PER_OP
            )
            
            net_profit = spread - total_gas_cost_usd

            log_msg = (
                f"Spread: ${spread:.2f} ({spread_pct:.4f}%) | "
                f"Gas: {current_gas_gwei:.2f} Gwei (${total_gas_cost_usd:.2f}) | "
                f"Neto: ${net_profit:.2f}"
            )

            if net_profit > 0:
                logger.info(f"OPORTUNIDAD DETECTADA | {target} | {log_msg}")
            else:
                logger.info(f"Analizando Mercado... | {log_msg}")

        except Exception as e:
            logger.error(f"Excepcion no manejada en loop principal: {e}", exc_info=True)
        
        time.sleep(Config.POLL_INTERVAL_SECONDS)

if __name__ == "__main__":
    try:
        run_bot()
    except KeyboardInterrupt:
        logger.warning("Bot detenido manualmente por el usuario.")