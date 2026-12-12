# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-12T18:29:47Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Sem execuções ainda.

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Sem execuções ainda.

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 1/1 | 0.1 | não | {"estacoes": 809, "com_onda": 199, "com_rajada": 513, "ate_3h": 809, "idade_med_min": 40.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 1/1 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 1/1 | 0.4 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 1/1 | 0.0 | * | {"itens": 0} |
| IBTrACS ACTIVE | 1/1 | 0.6 | * | {"sistemas": 3, "ultimo_registro": "2026-12-10 00:00:00", "amostra": [["BERTRAND", "SI"], ["XAVIER", "SP"], ["KAANI", "NI"]]} |
| IMD RSMC Nova Delhi | 1/1 | 2.1 | não | {} |
| Meteo-France La Reuniao | 1/1 | 1.1 | não | {} |
| BoM ciclones | 0/1 | 0.1 | não | HTTP 403 |
| Fiji Met | 1/1 | 2.2 | não | {} |
| Marinha do Brasil CHM | 0/1 | 0.0 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 1/1 | 0.8 | * | {"eventos": 961, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179710011 |
| USGS feed 1 h (latencia) | 1/1 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797100106000, "evento_mais_recente_min": 2.4} |
| PTWC Atom (tsunami.gov) | 1/1 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 1/1 | 0.0 | não | {"itens": 1, "titulos": ["45 miles E of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 1/1 | 0.2 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 1/1 | 0.2 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 1/1 | 0.5 | * | {"alertas": 567, "tipos": 25, "de_interesse": {"Wind Advisory": 22, "High Wind Warning": 9, "High Wind Watch": 1, "Cold Weather Advisory": 4, "Flood Warning": 9 |
| Meteoalarm Alemanha (CAP) | 1/1 | 65.4 | não | {"alertas": 459} |
| INMET Alert-AS (RSS) | 1/1 | 2.6 | não | {"itens": 87, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 1/1 | 2.1 | não | {"itens": 3} |

## 4. Oceano, climatologia e satélite (testes diários)

- Sem execuções ainda.

