# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-22T22:10:46Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 51 | sucesso: 51 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.4 min
- Última execução: 5153 estações | com temperatura 5110 | com rajada 935 | com neve 174 | SPECI 109 | com precipitação 402
- Formato lido: csv | linhas no cache 5153 | observações únicas 5153
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 41.3 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3215, Europa 823, America do Sul 339, Asia 281, Africa 153, Oriente Medio 142, Oceania 73, Asia Norte/Siberia 39, America Central/Caribe 30, Asia Central 29, Antartida 27, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5581
- Estações que emitiram SPECI no período: 1738

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 40/40; globalbroker.inmet.gov.br 39/40; gb.wis.cma.cn 40/40; wis2globalbroker.nws.noaa.gov 0/40
- Escutas bem-sucedidas: 40 de 40
- Última escuta (20.0 min via globalbroker.meteo.fr): 3137 mensagens únicas, 2330 estações distintas, 44 centros publicadores
- Subtópicos: synop 2790, ship 346, temp 1
- Latência (pubtime − datetime): mediana 5.4 min, p90 50.1 min
- Por região (estações da última escuta): America do Norte 1226, America do Sul 444, Europa 383, Africa 170, America Central/Caribe 44, Asia 41, Asia Norte/Siberia 7, Antartida 6, Oriente Medio 5, Asia Central 4
- Estações WIS2 distintas acumuladas: 7056
- Amostra BUFR SYNOP: baixados 18, decodificados 18; presença: temperatura 18, tmax_tmin 18, rajada 18, neve 18, precipitacao 18, tempo_presente 18
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 48/48 | 0.2 | não | {"estacoes": 809, "com_onda": 127, "com_rajada": 510, "ate_3h": 809, "idade_med_min": 39.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 48/48 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 48/48 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 48/48 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 48/48 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-20 00:00:00", "amostra": [["BERTRAND", "SI"], ["YANI", "SP"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 48/48 | 2.1 | não | {} |
| Meteo-France La Reuniao | 45/48 | 1.0 | não | {} |
| BoM ciclones | 0/48 | 0.1 | não | HTTP 403 |
| Fiji Met | 48/48 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/48 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 48/48 | 0.7 | * | {"eventos": 935, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 48/48 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797977371000, "evento_mais_recente_min": 16.8} |
| PTWC Atom (tsunami.gov) | 48/48 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 48/48 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 48/48 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 48/48 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 48/48 | 0.3 | * | {"alertas": 949, "tipos": 41, "de_interesse": {"Blizzard Warning": 5, "Flood Warning": 14, "Coastal Flood Warning": 8, "Wind Advisory": 65, "Flood Watch": 23, " |
| Meteoalarm Alemanha (CAP) | 40/48 | 12.7 | não | {"alertas": 145} |
| INMET Alert-AS (RSS) | 39/48 | 2.4 | não | {"itens": 89, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 47/48 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 46/46 | 3.4 | não | {"arquivos": 4963, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

