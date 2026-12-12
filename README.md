# Vista da Terra — Observatório Mundial de Extremos — Fase 0

**Somente testes** de acesso, cobertura, latência e estabilidade das fontes de dados.
Nenhum evento é detectado, nenhuma live é alimentada, nenhum dado do Open-Meteo é usado e não há GLM.

| Tarefa (no workflow único `fase0.yml`) | Frequência | O que mede |
|---|---|---|
| metar | a cada 15 min | METAR/SPECI global (NOAA AWC): estações, cobertura, intervalo entre relatórios, latência |
| wis2 | a cada 3 h (escuta 20 min) | WMO WIS 2.0: conexão aos Global Brokers, estações SYNOP, centros, latência, amostra BUFR (ecCodes) |
| horario | de hora em hora | Boias NDBC, ciclones oficiais (NHC, JTWC, JMA, IBTrACS e outros), eventos planetários (USGS, tsunami.gov, vulcões, VAAC) e alertas CAP (só validação) + relatório |
| diario | 1×/dia | OISST, Coral Reef Watch, GHCNd (viabilidade da climatologia 1991–2020), GHCNh, IMERG Early/Final |

- Código: branch `main`. Registros: branch `dados` (`logs/`, `estado/`, `relatorio/fase0.md`).
- IMERG exige conta gratuita NASA Earthdata. Com o token salvo no segredo `EARTHDATA_TOKEN`, o teste diário passa a medir a latência real.
- Este repositório é independente da live de terremotos (V106) e das lives de chuva, granizo e Centro-Norte.
