# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-27T22:57:39Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 73 | sucesso: 73 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.3 min, p90 13.3 min
- Última execução: 5119 estações | com temperatura 5063 | com rajada 429 | com neve 145 | SPECI 74 | com precipitação 298
- Formato lido: csv | linhas no cache 5119 | observações únicas 5119
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 25.3 min, p90 44.8 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3138, Europa 814, America do Sul 315, Asia 314, Africa 193, Oriente Medio 144, Oceania 75, Asia Norte/Siberia 38, Antartida 29, Asia Central 29, America Central/Caribe 28, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5495
- Estações que emitiram SPECI no período: 1916

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 56/56; globalbroker.inmet.gov.br 53/56; gb.wis.cma.cn 55/56; wis2globalbroker.nws.noaa.gov 0/56
- Escutas bem-sucedidas: 56 de 56
- Última escuta (20.0 min via globalbroker.meteo.fr): 1262 mensagens únicas, 870 estações distintas, 29 centros publicadores
- Subtópicos: synop 943, ship 317, wind-profile-radar 1, wind-profile 1
- Latência (pubtime − datetime): mediana 28.9 min, p90 35.1 min
- Por região (estações da última escuta): America do Sul 430, Europa 161, Oriente Medio 68, Oceania 51, America do Norte 41, Asia Central 40, Asia Norte/Siberia 28, Africa 24, Asia 19, America Central/Caribe 8
- Estações WIS2 distintas acumuladas: 7203
- Amostra BUFR SYNOP: baixados 24, decodificados 24; presença: temperatura 24, tmax_tmin 21, rajada 24, neve 8, precipitacao 23, tempo_presente 21
  - Falhas: HTTP 401

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 68/68 | 0.2 | não | {"estacoes": 801, "com_onda": 124, "com_rajada": 498, "ate_3h": 800, "idade_med_min": 39.0, "por_regiao": {"Africa": 1, "Asia": 19, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 68/68 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 68/68 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 68/68 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 68/68 | 0.5 | * | {"sistemas": 2, "ultimo_registro": "2026-12-24 00:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 68/68 | 2.1 | não | {} |
| Meteo-France La Reuniao | 63/68 | 1.0 | não | {} |
| BoM ciclones | 0/68 | 0.1 | não | HTTP 403 |
| Fiji Met | 68/68 | 5.8 | não | {} |
| Marinha do Brasil CHM | 0/68 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 68/68 | 0.6 | * | {"eventos": 934, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 68/68 | 0.0 | * | {"eventos": 11, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798412241000, "evento_mais_recente_min": 8.8} |
| PTWC Atom (tsunami.gov) | 68/68 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 68/68 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 68/68 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 68/68 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 68/68 | 0.3 | * | {"alertas": 674, "tipos": 33, "de_interesse": {"Flood Warning": 68, "High Wind Watch": 8, "Flood Watch": 24, "Brisk Wind Advisory": 5, "Coastal Flood Advisory": |
| Meteoalarm Alemanha (CAP) | 60/68 | 10.5 | não | {"alertas": 213} |
| INMET Alert-AS (RSS) | 58/68 | 2.4 | não | {"itens": 104, "titulos": ["Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Te |
| WMO SWIC (json) | 67/68 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 66/66 | 3.4 | não | {"arquivos": 4948, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261225", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1594790"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261225", "atraso_dias": 2, "tamanho_bytes": "11177927", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-27T06:59:59Z", "atraso_h": 4.4, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.04, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/361/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/360/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

