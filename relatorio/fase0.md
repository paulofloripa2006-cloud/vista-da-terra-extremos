# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-23T02:34:58Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 52 | sucesso: 52 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.4 min
- Última execução: 5108 estações | com temperatura 5064 | com rajada 660 | com neve 170 | SPECI 220 | com precipitação 309
- Formato lido: csv | linhas no cache 5108 | observações únicas 5108
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.5 min, p90 41.1 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3159, Europa 790, Asia 371, America do Sul 251, Africa 190, Oriente Medio 146, Oceania 75, Asia Norte/Siberia 41, Asia Central 30, Antartida 27, America Central/Caribe 26, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5583
- Estações que emitiram SPECI no período: 1764

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 41/41; globalbroker.inmet.gov.br 40/41; gb.wis.cma.cn 41/41; wis2globalbroker.nws.noaa.gov 0/41
- Escutas bem-sucedidas: 41 de 41
- Última escuta (20.0 min via globalbroker.meteo.fr): 3040 mensagens únicas, 1895 estações distintas, 55 centros publicadores
- Subtópicos: synop 2331, ship 634, temp 58, wind-profile-radar 17
- Latência (pubtime − datetime): mediana 19.9 min, p90 41.3 min
- Por região (estações da última escuta): America do Sul 625, Europa 437, America do Norte 403, Africa 201, Oriente Medio 94, Asia 94, Asia Central 18, Asia Norte/Siberia 10, Antartida 4, America Central/Caribe 4, Oceania 3, ? 2
- Estações WIS2 distintas acumuladas: 7081
- Amostra BUFR SYNOP: baixados 10, decodificados 10; presença: temperatura 10, tmax_tmin 10, rajada 10, neve 10, precipitacao 10, tempo_presente 10
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 49/49 | 0.2 | não | {"estacoes": 780, "com_onda": 130, "com_rajada": 512, "ate_3h": 780, "idade_med_min": 46.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 49/49 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 49/49 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 49/49 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 49/49 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-20 00:00:00", "amostra": [["BERTRAND", "SI"], ["YANI", "SP"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 49/49 | 2.1 | não | {} |
| Meteo-France La Reuniao | 46/49 | 1.0 | não | {} |
| BoM ciclones | 0/49 | 0.1 | não | HTTP 403 |
| Fiji Met | 49/49 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/49 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 49/49 | 0.8 | * | {"eventos": 916, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 49/49 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797993274000, "evento_mais_recente_min": 1.9} |
| PTWC Atom (tsunami.gov) | 49/49 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 49/49 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 49/49 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 49/49 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 49/49 | 0.3 | * | {"alertas": 936, "tipos": 37, "de_interesse": {"Flood Warning": 13, "Cold Weather Advisory": 31, "Extreme Cold Warning": 9, "Coastal Flood Advisory": 22, "High  |
| Meteoalarm Alemanha (CAP) | 41/49 | 12.6 | não | {"alertas": 130} |
| INMET Alert-AS (RSS) | 40/49 | 2.4 | não | {"itens": 84, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 48/49 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 47/47 | 3.4 | não | {"arquivos": 4932, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261220", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1592884"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261220", "atraso_dias": 2, "tamanho_bytes": "11114491", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 503, "erro": "HTTP 503"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-22T06:59:59Z", "atraso_h": 5.0, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.03, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/356/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/355/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

