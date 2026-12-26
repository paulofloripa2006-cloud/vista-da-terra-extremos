# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-26T14:59:23Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 66 | sucesso: 66 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.3 min
- Última execução: 5054 estações | com temperatura 5012 | com rajada 524 | com neve 150 | SPECI 149 | com precipitação 123
- Formato lido: csv | linhas no cache 5054 | observações únicas 5054
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.4 min, p90 42.8 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3014, Europa 853, Asia 384, Africa 232, America do Sul 226, Oriente Medio 154, Oceania 70, Asia Norte/Siberia 40, Asia Central 32, Antartida 26, America Central/Caribe 21, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5572
- Estações que emitiram SPECI no período: 1898

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 51/51; globalbroker.inmet.gov.br 49/51; gb.wis.cma.cn 50/51; wis2globalbroker.nws.noaa.gov 0/51
- Escutas bem-sucedidas: 51 de 51
- Última escuta (20.0 min via globalbroker.meteo.fr): 3936 mensagens únicas, 2150 estações distintas, 63 centros publicadores
- Subtópicos: synop 3298, ship 613, wind-profile-radar 21, temp 4
- Latência (pubtime − datetime): mediana 12.5 min, p90 50.1 min
- Por região (estações da última escuta): Europa 482, America do Sul 416, America do Norte 379, Asia Norte/Siberia 327, Asia 222, Africa 117, Asia Central 87, Oceania 49, America Central/Caribe 40, Oriente Medio 28, Antartida 3
- Estações WIS2 distintas acumuladas: 7184
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: HTTP 403; HTTP 403; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 62/62 | 0.2 | não | {"estacoes": 804, "com_onda": 184, "com_rajada": 511, "ate_3h": 803, "idade_med_min": 58.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 62/62 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 62/62 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 62/62 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 62/62 | 0.6 | * | {"sistemas": 2, "ultimo_registro": "2026-12-24 00:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 62/62 | 2.1 | não | {} |
| Meteo-France La Reuniao | 57/62 | 1.0 | não | {} |
| BoM ciclones | 0/62 | 0.1 | não | HTTP 403 |
| Fiji Met | 62/62 | 5.6 | não | {} |
| Marinha do Brasil CHM | 0/62 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 62/62 | 0.6 | * | {"eventos": 920, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 62/62 | 0.0 | * | {"eventos": 7, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798297140000, "evento_mais_recente_min": 1.1} |
| PTWC Atom (tsunami.gov) | 62/62 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 62/62 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 62/62 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 62/62 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 62/62 | 0.3 | * | {"alertas": 578, "tipos": 33, "de_interesse": {"Wind Advisory": 24, "High Wind Warning": 11, "Flood Watch": 7, "Flood Warning": 89, "Coastal Flood Advisory": 17 |
| Meteoalarm Alemanha (CAP) | 54/62 | 11.4 | não | {"alertas": 192} |
| INMET Alert-AS (RSS) | 52/62 | 2.4 | não | {"itens": 105, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Te |
| WMO SWIC (json) | 61/62 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 60/60 | 3.4 | não | {"arquivos": 4940, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261224", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1592166"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261224", "atraso_dias": 2, "tamanho_bytes": "11169059", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-26T05:59:59Z", "atraso_h": 5.2, "arquivos_listados": 360}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.11, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/360/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/359/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

