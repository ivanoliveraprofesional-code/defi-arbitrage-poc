# EVM DeFi Arbitrage Bot 🤖

Monitor de arbitraje de alta frecuencia para blockchains compatibles con EVM (Ethereum Mainnet).
Detecta discrepancias de precios entre los protocolos **Uniswap V2** y **SushiSwap** en tiempo real, calculando la rentabilidad neta ajustada dinámicamente por los costos de Gas (EIP-1559).

## 🏛 Arquitectura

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

## 🚀 Funcionalidades

* **Monitoreo en Tiempo Real:** Polling sincronizado bloque a bloque con la red Ethereum.
* **Cálculo de Profit Neto:** Rentabilidad ajustada por *Gas Fees* dinámicos. Implementa un oráculo interno que lee el `baseFeePerGas` del último bloque y aplica un `priorityFee` para estimación precisa de costos.
* **Arquitectura Limpia:** Código modular, tipado estricto y logging profesional.
* **Manejo de Errores:** Sistema robusto de reconexión a RPC y manejo de excepciones en llamadas a contratos.

## ⚠️ Consideraciones de Producción (Disclaimer)

Este software es una prueba de concepto (PoC) diseñada para demostrar la lógica de detección de oportunidades. Para un entorno de producción real, se deben considerar los siguientes vectores no manejados en esta versión:

1.  **Slippage (Deslizamiento):** No se calcula el impacto en el precio basado en el tamaño de la orden (*Price Impact* / *Liquidity Depth*).
2.  **MEV & Front-running:** Las transacciones enviadas a la mempool pública son susceptibles a ataques de *Sandwiching*. En producción, se recomienda integrar **Flashbots** para envíos de transacciones privadas que eviten la mempool pública.
3.  **Ejecución Atómica:** La compra y venta se simulan por separado en este script. Un bot real utilizaría un **Smart Contract propio (Solidity)** para ejecutar ambas operaciones en una sola transacción (`swap A -> B -> A`), garantizando que si una parte falla, toda la operación se revierte y no se pierden fondos.    