# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2027-01-01T02:52:19Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 88 | sucesso: 88 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.3 min, p90 13.2 min
- Última execução: 4939 estações | com temperatura 4899 | com rajada 200 | com neve 162 | SPECI 53 | com precipitação 163
- Formato lido: csv | linhas no cache 4939 | observações únicas 4939
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.5 min, p90 44.2 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3057, Europa 795, Asia 384, America do Sul 225, Africa 161, Oriente Medio 142, Oceania 73, Asia Norte/Siberia 39, Asia Central 30, America Central/Caribe 22, Antartida 9, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5544
- Estações que emitiram SPECI no período: 1985

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 68/68; globalbroker.inmet.gov.br 64/68; gb.wis.cma.cn 67/68; wis2globalbroker.nws.noaa.gov 0/68
- Escutas bem-sucedidas: 68 de 68
- Última escuta (20.0 min via globalbroker.meteo.fr): 4500 mensagens únicas, 2764 estações distintas, 59 centros publicadores
- Subtópicos: synop 3858, ship 624, wind-profile-radar 18
- Latência (pubtime − datetime): mediana 21.4 min, p90 50.1 min
- Por região (estações da última escuta): Europa 514, America do Sul 497, America do Norte 447, Asia 367, Asia Norte/Siberia 273, Oriente Medio 221, Asia Central 215, Africa 172, America Central/Caribe 52, Oceania 5, Antartida 1
- Estações WIS2 distintas acumuladas: 7268
- Amostra BUFR SYNOP: baixados 19, decodificados 19; presença: temperatura 19, tmax_tmin 19, rajada 19, neve 19, precipitacao 19, tempo_presente 19
  - Falhas: HTTP 401; HTTP 403; URLError: <urlopen error timed out>; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 82/82 | 0.2 | não | {"estacoes": 763, "com_onda": 184, "com_rajada": 503, "ate_3h": 761, "idade_med_min": 52.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 82/82 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 82/82 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 82/82 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 82/82 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 82/82 | 2.1 | não | {} |
| Meteo-France La Reuniao | 77/82 | 1.0 | não | {} |
| BoM ciclones | 0/82 | 0.1 | não | HTTP 403 |
| Fiji Met | 82/82 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/82 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 82/82 | 0.7 | * | {"eventos": 775, "m7": 1, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798771923000, "even |
| USGS feed 1 h (latencia) | 82/82 | 0.0 | * | {"eventos": 8, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798771920000, "evento_mais_recente_min": 4.0} |
| PTWC Atom (tsunami.gov) | 82/82 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 82/82 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 82/82 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 82/82 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 82/82 | 0.3 | * | {"alertas": 493, "tipos": 33, "de_interesse": {"Flood Warning": 56, "Flood Advisory": 6, "Wind Advisory": 18, "Brisk Wind Advisory": 16, "Flood Watch": 26, "Bli |
| Meteoalarm Alemanha (CAP) | 74/82 | 10.1 | não | {"alertas": 230} |
| INMET Alert-AS (RSS) | 72/82 | 2.4 | não | {"itens": 94, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempesta |
| WMO SWIC (json) | 81/82 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 80/80 | 3.4 | não | {"arquivos": 4880, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261229", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1593506"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261229", "atraso_dias": 2, "tamanho_bytes": "11196381", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 502, "erro": "HTTP 502"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-31T07:59:59Z", "atraso_h": 4.7, "arquivos_listados": 384}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.11, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/365/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/364/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

