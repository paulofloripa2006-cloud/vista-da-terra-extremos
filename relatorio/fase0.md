# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-20T13:33:11Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 41 | sucesso: 41 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.2 min, p90 13.2 min
- Última execução: 5162 estações | com temperatura 5119 | com rajada 263 | com neve 164 | SPECI 100 | com precipitação 161
- Formato lido: csv | linhas no cache 5162 | observações únicas 5162
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 41.0 min (medianas das execuções)
- Estações distintas vistas no período: 5623
- Por região (última execução): America do Norte 3027, Europa 878, Asia 395, America do Sul 261, Africa 248, Oriente Medio 161, Oceania 68, Asia Norte/Siberia 40, Asia Central 32, Antartida 28, America Central/Caribe 22, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5570
- Estações que emitiram SPECI no período: 1591

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 32/32; globalbroker.inmet.gov.br 32/32; gb.wis.cma.cn 32/32; wis2globalbroker.nws.noaa.gov 0/32
- Escutas bem-sucedidas: 32 de 32
- Última escuta (20.0 min via globalbroker.meteo.fr): 3543 mensagens únicas, 2429 estações distintas, 63 centros publicadores
- Subtópicos: synop 3063, ship 433, temp 47
- Latência (pubtime − datetime): mediana 5.4 min, p90 50.2 min
- Por região (estações da última escuta): America do Norte 1169, America do Sul 443, Europa 403, Africa 285, Asia 63, America Central/Caribe 47, Oriente Medio 5, Asia Norte/Siberia 5, Asia Central 4, Antartida 4, Oceania 1
- Estações WIS2 distintas acumuladas: 6925
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 39/39 | 0.2 | não | {"estacoes": 810, "com_onda": 130, "com_rajada": 517, "ate_3h": 810, "idade_med_min": 44.0, "por_regiao": {"Asia": 22, "Africa": 5, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 39/39 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 39/39 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 39/39 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 39/39 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 39/39 | 2.1 | não | {} |
| Meteo-France La Reuniao | 36/39 | 0.9 | não | {} |
| BoM ciclones | 0/39 | 0.1 | não | HTTP 403 |
| Fiji Met | 39/39 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/39 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 39/39 | 0.8 | * | {"eventos": 923, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 39/39 | 0.0 | * | {"eventos": 12, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797773513000, "evento_mais_recente_min": 9.4} |
| PTWC Atom (tsunami.gov) | 39/39 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 39/39 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 39/39 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 39/39 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 39/39 | 0.3 | * | {"alertas": 702, "tipos": 35, "de_interesse": {"High Wind Watch": 8, "Wind Advisory": 39, "High Wind Warning": 26, "Coastal Flood Advisory": 11, "Coastal Flood  |
| Meteoalarm Alemanha (CAP) | 31/39 | 13.7 | não | {"alertas": 97} |
| INMET Alert-AS (RSS) | 33/39 | 2.5 | não | {"itens": 79, "titulos": ["Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempe |
| WMO SWIC (json) | 38/39 | 0.5 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 37/37 | 3.4 | não | {"arquivos": 4890, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

