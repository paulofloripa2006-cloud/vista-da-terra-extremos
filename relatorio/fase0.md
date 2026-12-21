# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-21T19:12:47Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 46 | sucesso: 46 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.9 min, p90 13.4 min
- Última execução: 5135 estações | com temperatura 5084 | com rajada 373 | com neve 176 | SPECI 220 | com precipitação 267
- Formato lido: csv | linhas no cache 5135 | observações únicas 5135
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.8 min, p90 41.0 min (medianas das execuções)
- Estações distintas vistas no período: 5623
- Por região (última execução): America do Norte 3001, Europa 904, Asia 398, Africa 257, America do Sul 231, Oriente Medio 155, Oceania 71, Asia Norte/Siberia 41, Asia Central 32, Antartida 25, America Central/Caribe 18, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5570
- Estações que emitiram SPECI no período: 1670

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 36/36; globalbroker.inmet.gov.br 36/36; gb.wis.cma.cn 36/36; wis2globalbroker.nws.noaa.gov 0/36
- Escutas bem-sucedidas: 36 de 36
- Última escuta (20.0 min via globalbroker.meteo.fr): 1989 mensagens únicas, 1411 estações distintas, 28 centros publicadores
- Subtópicos: synop 1617, ship 358, temp 13, wind-profile-radar 1
- Latência (pubtime − datetime): mediana 34.8 min, p90 50.1 min
- Por região (estações da última escuta): America do Sul 804, America do Norte 297, Europa 159, America Central/Caribe 43, Asia Central 35, Africa 28, Asia Norte/Siberia 27, Oriente Medio 17, Asia 1
- Estações WIS2 distintas acumuladas: 6959
- Amostra BUFR SYNOP: baixados 14, decodificados 14; presença: temperatura 14, tmax_tmin 14, rajada 14, neve 14, precipitacao 14, tempo_presente 14
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 44/44 | 0.2 | não | {"estacoes": 798, "com_onda": 125, "com_rajada": 500, "ate_3h": 798, "idade_med_min": 41.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 44/44 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 44/44 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 44/44 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 44/44 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 44/44 | 2.1 | não | {} |
| Meteo-France La Reuniao | 41/44 | 1.0 | não | {} |
| BoM ciclones | 0/44 | 0.1 | não | HTTP 403 |
| Fiji Met | 44/44 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/44 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 44/44 | 0.8 | * | {"eventos": 926, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 44/44 | 0.0 | * | {"eventos": 11, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797880255000, "evento_mais_recente_min": 5.3} |
| PTWC Atom (tsunami.gov) | 44/44 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 44/44 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 44/44 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 44/44 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 44/44 | 0.3 | * | {"alertas": 766, "tipos": 37, "de_interesse": {"Coastal Flood Advisory": 9, "Coastal Flood Warning": 3, "High Wind Warning": 33, "Wind Advisory": 43, "Extreme C |
| Meteoalarm Alemanha (CAP) | 36/44 | 12.9 | não | {"alertas": 109} |
| INMET Alert-AS (RSS) | 36/44 | 2.5 | não | {"itens": 76, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Chuvas I |
| WMO SWIC (json) | 43/44 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 42/42 | 3.4 | não | {"arquivos": 4965, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

