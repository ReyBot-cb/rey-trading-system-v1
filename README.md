# Rey Trading System

Sistema completo de trading multi-mercado con validación de 65-70% threshold y gestión de riesgo.

## Características

- **Gestión de Riesgo**: 0.3-0.9 USDC por sector
- **Diversificación**: 4 sectores (spot, prediction, yield, arbitrage)  
- **Validación**: Umbral 65-70% para trades
- **Bankroll**: Optimizado para $30 USD
- **Mode**: Test/Paper trading actual

## Architecture

```
├── src/                    # Código fuente principal
│   ├── rey_complete_system.py  # Sistema principal
│   ├── rey_monitor.py          # Monitoreo real-time
│   └── btc_arb_analysis.py     # Análisis arbitraje BTC
├── config/                 # Configuraciones
├── docs/                   # Documentación
├── tests/                  # Tests automatizados
└── README.md              # Este archivo
```

## Instalación Rápida

```bash
python3 -m pip install -r requirements.txt
python3 -m pytest tests/
python3 src/rey_complete_system.py
```

## Activación Producción

1. Cambiar `test_mode=True` a `False`
2. Configurar API keys
3. Conectar base datos real
4. Activar logging production

## Status

✅ Sistema auditado y funcional
⚠️ Configurado en modo demo (requiere intervención manual para producción)