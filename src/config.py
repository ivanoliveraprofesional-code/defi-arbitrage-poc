import os
from dotenv import load_dotenv
from web3 import Web3

load_dotenv()

class Config:
    """
    Configuracion centralizada.
    Elimina numeros magicos definiendo constantes con nombres semanticos.
    """
    
    _RPC_URL = os.getenv("RPC_URL")
    if not _RPC_URL:
        raise ValueError("Error de Seguridad: Falta RPC_URL en el archivo .env")

    PROVIDER = Web3(Web3.HTTPProvider(_RPC_URL))

    # --- Direcciones ---
    WETH_ADDRESS = PROVIDER.to_checksum_address("0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2")
    USDC_ADDRESS = PROVIDER.to_checksum_address("0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48")
    UNISWAP_V2_ROUTER = PROVIDER.to_checksum_address("0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D")
    SUSHISWAP_ROUTER = PROVIDER.to_checksum_address("0xd9e1cE17f2641f24aE83637ab66a2cca9C378B9F")

    # --- Configuracion de Activos ---
    DECIMALS_USDC = 6
    
    # --- Constantes de Negocio --
    TRADING_AMOUNT_ETH = 1 
    
    # Parametros de Gas
    DEFAULT_PRIORITY_FEE_GWEI = 2
    ESTIMATED_GAS_PER_SWAP = 160000
    
    # Logica de Ejecucion
    SWAPS_PER_OP = 2
    POLL_INTERVAL_SECONDS = 3
    
    # Constantes Matematicas
    PERCENTAGE_MULTIPLIER = 100