# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-21T02:19:38Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 44 | sucesso: 44 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.9 min, p90 13.4 min
- Última execução: 5068 estações | com temperatura 5025 | com rajada 337 | com neve 176 | SPECI 170 | com precipitação 198
- Formato lido: csv | linhas no cache 5068 | observações únicas 5068
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.5 min, p90 41.1 min (medianas das execuções)
- Estações distintas vistas no período: 5623
- Por região (última execução): America do Norte 3152, Europa 791, Asia 324, America do Sul 291, Africa 180, Oriente Medio 130, Oceania 74, Asia Norte/Siberia 38, America Central/Caribe 32, Asia Central 29, Antartida 25, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5565
- Estações que emitiram SPECI no período: 1631

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 34/34; globalbroker.inmet.gov.br 34/34; gb.wis.cma.cn 34/34; wis2globalbroker.nws.noaa.gov 0/34
- Escutas bem-sucedidas: 34 de 34
- Última escuta (20.0 min via globalbroker.meteo.fr): 4130 mensagens únicas, 2782 estações distintas, 51 centros publicadores
- Subtópicos: synop 3527, ship 601, wind-profile-radar 2
- Latência (pubtime − datetime): mediana 20.7 min, p90 35.1 min
- Por região (estações da última escuta): America do Sul 633, Europa 454, Asia 420, America do Norte 381, Oriente Medio 286, Asia Norte/Siberia 260, Asia Central 198, Africa 133, America Central/Caribe 10, Oceania 4, Antartida 3
- Estações WIS2 distintas acumuladas: 6954
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: HTTP 403; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 42/42 | 0.2 | não | {"estacoes": 774, "com_onda": 186, "com_rajada": 512, "ate_3h": 774, "idade_med_min": 49.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 42/42 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 42/42 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 42/42 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 42/42 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 42/42 | 2.1 | não | {} |
| Meteo-France La Reuniao | 39/42 | 1.0 | não | {} |
| BoM ciclones | 0/42 | 0.1 | não | HTTP 403 |
| Fiji Met | 42/42 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/42 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 42/42 | 0.8 | * | {"eventos": 903, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 42/42 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797819524000, "evento_mais_recente_min": 10.1} |
| PTWC Atom (tsunami.gov) | 42/42 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 42/42 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 42/42 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 42/42 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 42/42 | 0.3 | * | {"alertas": 743, "tipos": 38, "de_interesse": {"Wind Advisory": 57, "High Wind Warning": 41, "Coastal Flood Advisory": 13, "Flood Warning": 17, "Brisk Wind Advi |
| Meteoalarm Alemanha (CAP) | 34/42 | 13.1 | não | {"alertas": 87} |
| INMET Alert-AS (RSS) | 35/42 | 2.5 | não | {"itens": 76, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Chuvas I |
| WMO SWIC (json) | 41/42 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 40/40 | 3.4 | não | {"arquivos": 4938, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261218", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1590734"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261218", "atraso_dias": 2, "tamanho_bytes": "11052573", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-20T04:59:59Z", "atraso_h": 5.4, "arquivos_listados": 348}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.14, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/354/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/353/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

