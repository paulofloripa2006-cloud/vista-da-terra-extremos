# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-12T22:56:47Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 13 | sucesso: 13 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.3 min, p90 13.5 min
- Última execução: 5096 estações | com temperatura 5055 | com rajada 1009 | com neve 269 | SPECI 236 | com precipitação 273
- Formato lido: csv | linhas no cache 5096 | observações únicas 5096
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 8.2 min, p90 12.3 min (medianas das execuções)
- Estações distintas vistas no período: 5261
- Por região (última execução): America do Norte 3160, Europa 816, America do Sul 316, Asia 290, Africa 180, Oriente Medio 136, Oceania 75, Asia Norte/Siberia 37, America Central/Caribe 32, Asia Central 29, Antartida 23, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 1789, 40-70: 3064, 70-130: 7, <20min: 91, >130: 1
- Estações que emitiram SPECI no período: 508

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 9/9; globalbroker.inmet.gov.br 9/9; gb.wis.cma.cn 9/9; wis2globalbroker.nws.noaa.gov 0/9
- Escutas bem-sucedidas: 9 de 9
- Última escuta (20.0 min via globalbroker.meteo.fr): 4687 mensagens únicas, 2749 estações distintas, 69 centros publicadores
- Subtópicos: synop 3528, ship 1141, temp 15, wind-profile-radar 2, wind-profile 1
- Latência (pubtime − datetime): mediana 12.6 min, p90 35.8 min
- Por região (estações da última escuta): America do Sul 695, Europa 686, Asia 405, Africa 353, America do Norte 338, Asia Norte/Siberia 93, Oriente Medio 90, Oceania 51, Asia Central 23, America Central/Caribe 13, Antartida 2
- Estações WIS2 distintas acumuladas: 6039
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 14/14 | 0.2 | não | {"estacoes": 816, "com_onda": 204, "com_rajada": 519, "ate_3h": 814, "idade_med_min": 56.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 14/14 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 14/14 | 0.4 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 14/14 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 14/14 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-10 00:00:00", "amostra": [["BERTRAND", "SI"], ["XAVIER", "SP"], ["KAANI", "NI"]]} |
| IMD RSMC Nova Delhi | 14/14 | 2.0 | não | {} |
| Meteo-France La Reuniao | 14/14 | 0.9 | não | {} |
| BoM ciclones | 0/14 | 0.1 | não | HTTP 403 |
| Fiji Met | 14/14 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/14 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 14/14 | 0.6 | * | {"eventos": 972, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179711619 |
| USGS feed 1 h (latencia) | 14/14 | 0.0 | * | {"eventos": 6, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797116161000, "evento_mais_recente_min": 2.7} |
| PTWC Atom (tsunami.gov) | 14/14 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 14/14 | 0.1 | não | {"itens": 1, "titulos": ["45 miles E of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 14/14 | 0.0 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 14/14 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 14/14 | 0.3 | * | {"alertas": 655, "tipos": 29, "de_interesse": {"Cold Weather Advisory": 5, "Coastal Flood Advisory": 1, "Flood Advisory": 1, "Freeze Warning": 4, "Wind Advisory |
| Meteoalarm Alemanha (CAP) | 8/14 | 40.5 | não | {"alertas": 468} |
| INMET Alert-AS (RSS) | 13/14 | 2.3 | não | {"itens": 87, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 14/14 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 12/12 | 3.4 | não | {"arquivos": 4895, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261211", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1571569"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261211", "atraso_dias": 1, "tamanho_bytes": "11039388", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-12T16:59:59Z", "atraso_h": 4.7, "arquivos_listados": 492}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.28, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/346/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/345/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

