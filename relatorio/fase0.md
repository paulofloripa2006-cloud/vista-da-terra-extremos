# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-19T00:40:28Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 33 | sucesso: 33 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.4 min, p90 13.4 min
- Última execução: 5068 estações | com temperatura 5028 | com rajada 312 | com neve 191 | SPECI 182 | com precipitação 195
- Formato lido: csv | linhas no cache 5068 | observações únicas 5068
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 24.0 min, p90 39.5 min (medianas das execuções)
- Estações distintas vistas no período: 5619
- Por região (última execução): America do Norte 3159, Europa 801, Asia 333, America do Sul 269, Africa 178, Oriente Medio 131, Oceania 73, Asia Norte/Siberia 38, America Central/Caribe 29, Asia Central 29, Antartida 26, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 40-70: 2, >130: 5554
- Estações que emitiram SPECI no período: 1509

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 26/26; globalbroker.inmet.gov.br 26/26; gb.wis.cma.cn 26/26; wis2globalbroker.nws.noaa.gov 0/26
- Escutas bem-sucedidas: 26 de 26
- Última escuta (20.0 min via globalbroker.meteo.fr): 6017 mensagens únicas, 2740 estações distintas, 59 centros publicadores
- Subtópicos: synop 5052, ship 779, temp 166, wind-profile-radar 20
- Latência (pubtime − datetime): mediana 20.2 min, p90 29.6 min
- Por região (estações da última escuta): America do Sul 671, Europa 660, Asia 465, Oriente Medio 286, America do Norte 200, Asia Central 196, Asia Norte/Siberia 194, Africa 45, America Central/Caribe 10, ? 5, Antartida 4, Oceania 4
- Estações WIS2 distintas acumuladas: 6826
- Amostra BUFR SYNOP: baixados 14, decodificados 14; presença: temperatura 14, tmax_tmin 14, rajada 14, neve 14, precipitacao 14, tempo_presente 14
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 32/32 | 0.2 | não | {"estacoes": 794, "com_onda": 135, "com_rajada": 506, "ate_3h": 794, "idade_med_min": 70.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 32/32 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 32/32 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 32/32 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 32/32 | 0.4 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 32/32 | 2.1 | não | {} |
| Meteo-France La Reuniao | 31/32 | 0.9 | não | {} |
| BoM ciclones | 0/32 | 0.1 | não | HTTP 403 |
| Fiji Met | 32/32 | 5.5 | não | {} |
| Marinha do Brasil CHM | 0/32 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 32/32 | 0.7 | * | {"eventos": 903, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 32/32 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797640800000, "evento_mais_recente_min": 17.2} |
| PTWC Atom (tsunami.gov) | 32/32 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 32/32 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 32/32 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 32/32 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 32/32 | 0.3 | * | {"alertas": 625, "tipos": 29, "de_interesse": {"Flash Flood Watch": 1, "High Wind Warning": 17, "Wind Advisory": 11, "Brisk Wind Advisory": 8, "Coastal Flood Ad |
| Meteoalarm Alemanha (CAP) | 24/32 | 15.4 | não | {"alertas": 165} |
| INMET Alert-AS (RSS) | 28/32 | 2.6 | não | {"itens": 84, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 32/32 | 0.5 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 30/30 | 3.4 | não | {"arquivos": 4870, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261216", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1598397"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261216", "atraso_dias": 2, "tamanho_bytes": "11018442", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-18T05:59:59Z", "atraso_h": 4.8, "arquivos_listados": 360}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.32, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/352/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/351/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

