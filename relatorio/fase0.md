# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-20T18:36:09Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 42 | sucesso: 42 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.9 min, p90 13.2 min
- Última execução: 5271 estações | com temperatura 5225 | com rajada 397 | com neve 187 | SPECI 103 | com precipitação 176
- Formato lido: csv | linhas no cache 5271 | observações únicas 5271
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.5 min, p90 41.1 min (medianas das execuções)
- Estações distintas vistas no período: 5623
- Por região (última execução): America do Norte 3169, Europa 876, America do Sul 318, Asia 308, Africa 247, Oriente Medio 154, Oceania 68, Asia Norte/Siberia 38, America Central/Caribe 33, Asia Central 30, Antartida 28, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5571
- Estações que emitiram SPECI no período: 1600

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 33/33; globalbroker.inmet.gov.br 33/33; gb.wis.cma.cn 33/33; wis2globalbroker.nws.noaa.gov 0/33
- Escutas bem-sucedidas: 33 de 33
- Última escuta (20.0 min via globalbroker.meteo.fr): 4158 mensagens únicas, 2891 estações distintas, 76 centros publicadores
- Subtópicos: synop 3468, ship 674, wind-profile-radar 16
- Latência (pubtime − datetime): mediana 9.1 min, p90 60.1 min
- Por região (estações da última escuta): America do Norte 1165, Europa 783, Africa 334, Asia 274, America do Sul 166, Oriente Medio 93, Oceania 50, Asia Central 16, Asia Norte/Siberia 5, America Central/Caribe 3, Antartida 2
- Estações WIS2 distintas acumuladas: 6947
- Amostra BUFR SYNOP: baixados 14, decodificados 14; presença: temperatura 14, tmax_tmin 14, rajada 14, neve 14, precipitacao 14, tempo_presente 14
  - Falhas: HTTP 502; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 40/40 | 0.2 | não | {"estacoes": 800, "com_onda": 126, "com_rajada": 512, "ate_3h": 800, "idade_med_min": 47.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 40/40 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 40/40 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 40/40 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 40/40 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 40/40 | 2.1 | não | {} |
| Meteo-France La Reuniao | 37/40 | 1.0 | não | {} |
| BoM ciclones | 0/40 | 0.1 | não | HTTP 403 |
| Fiji Met | 40/40 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/40 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 40/40 | 0.8 | * | {"eventos": 928, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 40/40 | 0.0 | * | {"eventos": 6, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797791743000, "evento_mais_recente_min": 8.7} |
| PTWC Atom (tsunami.gov) | 40/40 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 40/40 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 40/40 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 40/40 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 40/40 | 0.3 | * | {"alertas": 621, "tipos": 35, "de_interesse": {"Wind Advisory": 46, "Freeze Warning": 2, "High Wind Watch": 9, "Coastal Flood Watch": 4, "Coastal Flood Advisory |
| Meteoalarm Alemanha (CAP) | 32/40 | 13.5 | não | {"alertas": 100} |
| INMET Alert-AS (RSS) | 34/40 | 2.5 | não | {"itens": 83, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Chuvas I |
| WMO SWIC (json) | 39/40 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 38/38 | 3.4 | não | {"arquivos": 4892, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

