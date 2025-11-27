# EVM DeFi Arbitrage Bot

Monitor de arbitraje de alta frecuencia para blockchains compatibles con EVM (Ethereum Mainnet).
Detecta discrepancias de precios entre los protocolos **Uniswap V2** y **SushiSwap** en tiempo real, calculando la rentabilidad neta ajustada dinámicamente por los costos de Gas (EIP-1559).

## Arquitectura

El sistema utiliza una Arquitectura Orientada a Servicios (SOA) para desacoplar la lógica de precios, la estimación de gas y la ejecución.

```mermaid
graph TD
    A[ArbitrageBot] -->|Consulta Precios| B(DexService)
    A -->|Estima Fees| C(GasService)
    B -->|Query Smart Contract| D[Uniswap V2 Router]
    B -->|Query Smart Contract| E[SushiSwap V2 Router]
    C -->|RPC Call| F[Ethereum Node / Alchemy]
    D -->|Return AmountsOut| B
    E -->|Return AmountsOut| B
    A -->|Log Oportunidad| G[Consola/Dashboard]
```    

## Funcionalidades

* **Monitoreo en Tiempo Real:** Polling sincronizado bloque a bloque con la red Ethereum.
* **Cálculo de Profit Neto:** Rentabilidad ajustada por *Gas Fees* dinámicos. Implementa un oráculo interno que lee el `baseFeePerGas` del último bloque y aplica un `priorityFee` para estimación precisa de costos.
* **Arquitectura Limpia:** Código modular, tipado estricto y logging profesional.
* **Manejo de Errores:** Sistema robusto de reconexión a RPC y manejo de excepciones en llamadas a contratos.

## Consideraciones de Producción (Disclaimer)

Este software es una prueba de concepto (PoC) diseñada para demostrar la lógica de detección de oportunidades. Para un entorno de producción real, se deben considerar los siguientes vectores no manejados en esta versión:

1.  **Slippage (Deslizamiento):** No se calcula el impacto en el precio basado en el tamaño de la orden (*Price Impact* / *Liquidity Depth*).
2.  **MEV & Front-running:** Las transacciones enviadas a la mempool pública son susceptibles a ataques de *Sandwiching*. En producción, se recomienda integrar **Flashbots** para envíos de transacciones privadas que eviten la mempool pública.
3.  **Ejecución Atómica:** La compra y venta se simulan por separado en este script. Un bot real utilizaría un **Smart Contract propio (Solidity)** para ejecutar ambas operaciones en una sola transacción (`swap A -> B -> A`), garantizando que si una parte falla, toda la operación se revierte y no se pierden fondos.    

## Tech Stack

* **Python 3.10+**
* **Web3.py:** Interacción directa con nodos RPC y Smart Contracts.
* **Infura/Alchemy:** Proveedores de infraestructura de nodos (RPC).
* **Unittest:** Framework de pruebas para validación de lógica y servicios.

## Configuracion Local

Siga estos pasos para ejecutar el proyecto en su entorno local:

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/IvanOlivera/evm-arbitrage-bot.git](https://github.com/IvanOlivera/evm-arbitrage-bot.git)
    cd evm-arbitrage-bot
    ```

2.  **Instalar dependencias:**
    Se recomienda usar un entorno virtual.
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configurar Variables de Entorno:**
    Cree un archivo `.env` en la raíz del proyecto y agregue su URL de conexión RPC (Alchemy o Infura):
    ```env
    RPC_URL=[https://eth-mainnet.g.alchemy.com/v2/SU_CLAVE_API_AQUI](https://eth-mainnet.g.alchemy.com/v2/SU_CLAVE_API_AQUI)
    ```

## Uso y Comandos

El proyecto incluye un script de automatización `manage.py` para facilitar la ejecución de tareas de desarrollo y producción:

* **Ejecutar Pruebas (Unit & Integration):**
    ```bash
    python manage.py test
    ```
    *Valida la lógica de negocio y los servicios simulados (mocking).*

* **Iniciar el Bot:**
    ```bash
    python manage.py start
    ```
    *Inicia el monitor en la red principal (Mainnet).*

* **Modo CI/CD (Integración Continua Local):**
    ```bash
    python manage.py ci
    ```
    *Ejecuta la suite de pruebas primero. Si (y solo si) las pruebas pasan, inicia el bot automáticamente. Recomendado para evitar errores en ejecución.*

## Ejemplo de Salida (Logs)

Muestra de la ejecución en consola detectando una oportunidad de arbitraje real:

```text
[INFO] Modo CI/CD: Validando codigo antes de ejecutar...
[OK] Todas las pruebas finalizaron exitosamente.
[INFO] Validacion exitosa. Procediendo al inicio del sistema...
[INFO] Iniciando Bot de Arbitraje...
[INFO] - Conectado a Ethereum Mainnet. Bloque Actual: 23891724
[INFO] - Iniciando Monitor de Arbitraje (WETH/USDC)...
[INFO] - [OK] OPORTUNIDAD | Comprar Sushi -> Vender Uni | Spread: $11.71 (0.38%) | Gas: 2.05 Gwei ($1.97) | Neto: $9.74
