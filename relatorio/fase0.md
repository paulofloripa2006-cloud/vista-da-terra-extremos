# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-29T13:41:41Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 78 | sucesso: 78 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.8 min, p90 13.2 min
- Última execução: 5074 estações | com temperatura 5025 | com rajada 325 | com neve 163 | SPECI 348 | com precipitação 250
- Formato lido: csv | linhas no cache 5074 | observações únicas 5074
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 24.2 min, p90 45.3 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 2974, Europa 897, Asia 389, America do Sul 252, Africa 218, Oriente Medio 157, Oceania 67, Asia Norte/Siberia 41, Asia Central 32, Antartida 27, America Central/Caribe 18, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5484
- Estações que emitiram SPECI no período: 1934

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 60/60; globalbroker.inmet.gov.br 56/60; gb.wis.cma.cn 59/60; wis2globalbroker.nws.noaa.gov 0/60
- Escutas bem-sucedidas: 60 de 60
- Última escuta (20.0 min via globalbroker.meteo.fr): 3508 mensagens únicas, 2716 estações distintas, 40 centros publicadores
- Subtópicos: synop 2996, ship 507, wind-profile-radar 4, temp 1
- Latência (pubtime − datetime): mediana 28.0 min, p90 40.1 min
- Por região (estações da última escuta): America do Sul 589, America do Norte 545, Asia 477, Asia Norte/Siberia 338, Europa 208, Oriente Medio 199, Asia Central 196, Africa 153, America Central/Caribe 8, Oceania 3
- Estações WIS2 distintas acumuladas: 7237
- Amostra BUFR SYNOP: baixados 15, decodificados 15; presença: temperatura 15, tmax_tmin 15, rajada 15, neve 15, precipitacao 15, tempo_presente 15
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 73/73 | 0.2 | não | {"estacoes": 804, "com_onda": 129, "com_rajada": 504, "ate_3h": 802, "idade_med_min": 47.0, "por_regiao": {"Asia": 21, "Africa": 4, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 73/73 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 73/73 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 73/73 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 73/73 | 0.5 | * | {"sistemas": 2, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 73/73 | 2.1 | não | {} |
| Meteo-France La Reuniao | 68/73 | 1.0 | não | {} |
| BoM ciclones | 0/73 | 0.1 | não | HTTP 403 |
| Fiji Met | 73/73 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/73 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 73/73 | 0.7 | * | {"eventos": 908, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 73/73 | 0.0 | * | {"eventos": 12, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798551676000, "evento_mais_recente_min": 6.5} |
| PTWC Atom (tsunami.gov) | 73/73 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 73/73 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 73/73 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 73/73 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 73/73 | 0.3 | * | {"alertas": 816, "tipos": 35, "de_interesse": {"Flood Warning": 94, "Flood Advisory": 3, "Freeze Watch": 1, "Brisk Wind Advisory": 34, "Wind Advisory": 19, "Coa |
| Meteoalarm Alemanha (CAP) | 65/73 | 10.2 | não | {"alertas": 147} |
| INMET Alert-AS (RSS) | 63/73 | 2.4 | não | {"itens": 99, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Baixa Um |
| WMO SWIC (json) | 72/73 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 71/71 | 3.4 | não | {"arquivos": 4894, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261227", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1593381"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261227", "atraso_dias": 2, "tamanho_bytes": "11202282", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-29T07:59:59Z", "atraso_h": 5.0, "arquivos_listados": 384}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.35, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/363/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/362/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

