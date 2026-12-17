# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-17T19:07:19Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 26 | sucesso: 26 (100.0%)
- Atraso do agendamento do GitHub: mediana 10.4 min, p90 13.4 min
- Última execução: 5289 estações | com temperatura 5244 | com rajada 402 | com neve 269 | SPECI 257 | com precipitação 259
- Formato lido: csv | linhas no cache 5289 | observações únicas 5289
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 23.1 min, p90 32.9 min (medianas das execuções)
- Estações distintas vistas no período: 5605
- Por região (última execução): America do Norte 3163, Europa 884, America do Sul 348, Asia 319, Africa 226, Oriente Medio 153, Oceania 67, Asia Norte/Siberia 40, America Central/Caribe 30, Asia Central 30, Antartida 27, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 15, 40-70: 149, 70-130: 1, >130: 5268
- Estações que emitiram SPECI no período: 1382

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 21/21; globalbroker.inmet.gov.br 21/21; gb.wis.cma.cn 21/21; wis2globalbroker.nws.noaa.gov 0/21
- Escutas bem-sucedidas: 21 de 21
- Última escuta (20.0 min via globalbroker.meteo.fr): 3392 mensagens únicas, 2270 estações distintas, 57 centros publicadores
- Subtópicos: synop 2959, ship 428, temp 3, wind-profile-radar 2
- Latência (pubtime − datetime): mediana 5.4 min, p90 50.2 min
- Por região (estações da última escuta): America do Norte 1056, America do Sul 470, Europa 394, Africa 237, Asia 52, America Central/Caribe 45, Asia Norte/Siberia 6, Asia Central 4, Antartida 4, Oceania 1, Oriente Medio 1
- Estações WIS2 distintas acumuladas: 6714
- Amostra BUFR SYNOP: baixados 15, decodificados 15; presença: temperatura 15, tmax_tmin 15, rajada 15, neve 15, precipitacao 15, tempo_presente 15
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 26/26 | 0.2 | não | {"estacoes": 815, "com_onda": 129, "com_rajada": 513, "ate_3h": 815, "idade_med_min": 37.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 26/26 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 26/26 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 26/26 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 26/26 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 26/26 | 2.1 | não | {} |
| Meteo-France La Reuniao | 25/26 | 0.9 | não | {} |
| BoM ciclones | 0/26 | 0.1 | não | HTTP 403 |
| Fiji Met | 26/26 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/26 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 26/26 | 0.7 | * | {"eventos": 956, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179753442 |
| USGS feed 1 h (latencia) | 26/26 | 0.0 | * | {"eventos": 7, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797534420000, "evento_mais_recente_min": 10.5} |
| PTWC Atom (tsunami.gov) | 26/26 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 26/26 | 0.1 | não | {"itens": 1, "titulos": ["45 miles NW of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 26/26 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 26/26 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 26/26 | 0.3 | * | {"alertas": 422, "tipos": 31, "de_interesse": {"High Wind Warning": 6, "High Wind Watch": 13, "Flash Flood Warning": 1, "Flood Advisory": 2, "Coastal Flood Watc |
| Meteoalarm Alemanha (CAP) | 18/26 | 22.8 | não | {"alertas": 211} |
| INMET Alert-AS (RSS) | 22/26 | 2.5 | não | {"itens": 85, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempesta |
| WMO SWIC (json) | 26/26 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 24/24 | 3.4 | não | {"arquivos": 4913, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261215", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1596143"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261215", "atraso_dias": 2, "tamanho_bytes": "11050508", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-17T05:59:59Z", "atraso_h": 5.2, "arquivos_listados": 360}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.02, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/351/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/350/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

