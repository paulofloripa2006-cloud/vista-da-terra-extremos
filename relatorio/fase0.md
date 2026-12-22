# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-22T09:08:45Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 49 | sucesso: 49 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.2 min, p90 13.4 min
- Última execução: 5023 estações | com temperatura 4983 | com rajada 526 | com neve 161 | SPECI 225 | com precipitação 154
- Formato lido: csv | linhas no cache 5023 | observações únicas 5023
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 41.0 min (medianas das execuções)
- Estações distintas vistas no período: 5623
- Por região (última execução): America do Norte 3027, Europa 870, Asia 408, Africa 216, America do Sul 165, Oriente Medio 155, Oceania 66, Asia Norte/Siberia 42, Asia Central 32, Antartida 25, America Central/Caribe 15, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5572
- Estações que emitiram SPECI no período: 1707

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 38/38; globalbroker.inmet.gov.br 37/38; gb.wis.cma.cn 38/38; wis2globalbroker.nws.noaa.gov 0/38
- Escutas bem-sucedidas: 38 de 38
- Última escuta (20.0 min via globalbroker.meteo.fr): 5644 mensagens únicas, 2886 estações distintas, 81 centros publicadores
- Subtópicos: synop 4917, ship 708, wind-profile-radar 16, temp 3
- Latência (pubtime − datetime): mediana 10.1 min, p90 15.3 min
- Por região (estações da última escuta): America do Norte 1194, Europa 875, Africa 361, Asia 218, America do Sul 121, Oceania 51, Asia Central 39, America Central/Caribe 10, Antartida 9, Asia Norte/Siberia 5, Oriente Medio 3
- Estações WIS2 distintas acumuladas: 6978
- Amostra BUFR SYNOP: baixados 19, decodificados 19; presença: temperatura 19, tmax_tmin 19, rajada 19, neve 19, precipitacao 19, tempo_presente 19
  - Falhas: URLError: <urlopen error timed out>; HTTP 401; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 46/46 | 0.2 | não | {"estacoes": 811, "com_onda": 129, "com_rajada": 508, "ate_3h": 811, "idade_med_min": 38.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 46/46 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 46/46 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 46/46 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 46/46 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 46/46 | 2.1 | não | {} |
| Meteo-France La Reuniao | 43/46 | 1.0 | não | {} |
| BoM ciclones | 0/46 | 0.1 | não | HTTP 403 |
| Fiji Met | 46/46 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/46 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 46/46 | 0.7 | * | {"eventos": 910, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 46/46 | 0.0 | * | {"eventos": 4, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797930509000, "evento_mais_recente_min": 18.5} |
| PTWC Atom (tsunami.gov) | 46/46 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 46/46 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 46/46 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 46/46 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 46/46 | 0.3 | * | {"alertas": 845, "tipos": 37, "de_interesse": {"Wind Advisory": 47, "Extreme Cold Warning": 3, "Coastal Flood Watch": 7, "Coastal Flood Advisory": 18, "High Win |
| Meteoalarm Alemanha (CAP) | 38/46 | 12.8 | não | {"alertas": 112} |
| INMET Alert-AS (RSS) | 38/46 | 2.4 | não | {"itens": 80, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Tem |
| WMO SWIC (json) | 45/46 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 44/44 | 3.4 | não | {"arquivos": 5022, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261219", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1588939"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261219", "atraso_dias": 2, "tamanho_bytes": "11064040", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-21T06:59:59Z", "atraso_h": 5.2, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.11, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/355/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/354/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

