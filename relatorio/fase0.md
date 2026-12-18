# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-18T20:39:13Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 32 | sucesso: 32 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.4 min, p90 13.4 min
- Última execução: 5176 estações | com temperatura 5133 | com rajada 453 | com neve 190 | SPECI 121 | com precipitação 161
- Formato lido: csv | linhas no cache 5176 | observações únicas 5176
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 23.8 min, p90 39.3 min (medianas das execuções)
- Estações distintas vistas no período: 5618
- Por região (última execução): America do Norte 3187, Europa 834, America do Sul 342, Asia 283, Africa 190, Oriente Medio 142, Oceania 71, Asia Norte/Siberia 37, America Central/Caribe 32, Asia Central 29, Antartida 27, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 1, 40-70: 3, >130: 5550
- Estações que emitiram SPECI no período: 1493

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 25/25; globalbroker.inmet.gov.br 25/25; gb.wis.cma.cn 25/25; wis2globalbroker.nws.noaa.gov 0/25
- Escutas bem-sucedidas: 25 de 25
- Última escuta (20.0 min via globalbroker.meteo.fr): 1633 mensagens únicas, 995 estações distintas, 24 centros publicadores
- Subtópicos: synop 1182, ship 447, wind-profile-radar 3, wind-profile 1
- Latência (pubtime − datetime): mediana 17.5 min, p90 50.2 min
- Por região (estações da última escuta): America do Norte 389, America do Sul 374, Europa 157, America Central/Caribe 42, Africa 24, Asia 4, Asia Central 4, Asia Norte/Siberia 1
- Estações WIS2 distintas acumuladas: 6817
- Amostra BUFR SYNOP: baixados 18, decodificados 18; presença: temperatura 18, tmax_tmin 18, rajada 18, neve 18, precipitacao 18, tempo_presente 18
  - Falhas: HTTP 403; HTTP 403; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 31/31 | 0.2 | não | {"estacoes": 802, "com_onda": 131, "com_rajada": 510, "ate_3h": 802, "idade_med_min": 49.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 31/31 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 31/31 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 31/31 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 31/31 | 0.4 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 31/31 | 2.1 | não | {} |
| Meteo-France La Reuniao | 30/31 | 0.9 | não | {} |
| BoM ciclones | 0/31 | 0.1 | não | HTTP 403 |
| Fiji Met | 31/31 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/31 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 31/31 | 0.8 | * | {"eventos": 940, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 31/31 | 0.0 | * | {"eventos": 10, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797626304000, "evento_mais_recente_min": 8.7} |
| PTWC Atom (tsunami.gov) | 31/31 | 0.1 | não | {"itens": 0, "titulos": []} |
| NTWC Atom (tsunami.gov) | 31/31 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 31/31 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 31/31 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 31/31 | 0.3 | * | {"alertas": 520, "tipos": 30, "de_interesse": {"Flood Advisory": 2, "Brisk Wind Advisory": 6, "Flood Warning": 20, "Wind Advisory": 5, "High Wind Warning": 17,  |
| Meteoalarm Alemanha (CAP) | 23/31 | 15.5 | não | {"alertas": 167} |
| INMET Alert-AS (RSS) | 27/31 | 2.6 | não | {"itens": 89, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 31/31 | 0.5 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 29/29 | 3.4 | não | {"arquivos": 4861, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

