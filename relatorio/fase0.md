# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-31T15:27:06Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 85 | sucesso: 85 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.2 min, p90 13.2 min
- Última execução: 5023 estações | com temperatura 4980 | com rajada 292 | com neve 151 | SPECI 219 | com precipitação 171
- Formato lido: csv | linhas no cache 5023 | observações únicas 5023
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.4 min, p90 44.8 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 2972, Europa 874, Asia 400, Africa 247, America do Sul 198, Oriente Medio 159, Oceania 69, Asia Norte/Siberia 39, Asia Central 32, America Central/Caribe 18, Antartida 13, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5525
- Estações que emitiram SPECI no período: 1970

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 67/67; globalbroker.inmet.gov.br 63/67; gb.wis.cma.cn 66/67; wis2globalbroker.nws.noaa.gov 0/67
- Escutas bem-sucedidas: 67 de 67
- Última escuta (20.0 min via globalbroker.meteo.fr): 3190 mensagens únicas, 2005 estações distintas, 73 centros publicadores
- Subtópicos: synop 2456, ship 679, temp 38, wind-profile-radar 17
- Latência (pubtime − datetime): mediana 10.1 min, p90 21.3 min
- Por região (estações da última escuta): Europa 727, America do Norte 426, Africa 291, Asia 202, America do Sul 188, Oriente Medio 90, Oceania 51, Asia Central 19, America Central/Caribe 5, Asia Norte/Siberia 4, Antartida 2
- Estações WIS2 distintas acumuladas: 7266
- Amostra BUFR SYNOP: baixados 13, decodificados 13; presença: temperatura 13, tmax_tmin 13, rajada 13, neve 13, precipitacao 13, tempo_presente 13
  - Falhas: URLError: <urlopen error timed out>; HTTP 401; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 80/80 | 0.2 | não | {"estacoes": 803, "com_onda": 192, "com_rajada": 492, "ate_3h": 801, "idade_med_min": 39.0, "por_regiao": {"Asia": 21, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 80/80 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 80/80 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 80/80 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 80/80 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 80/80 | 2.1 | não | {} |
| Meteo-France La Reuniao | 75/80 | 1.0 | não | {} |
| BoM ciclones | 0/80 | 0.1 | não | HTTP 403 |
| Fiji Met | 80/80 | 5.8 | não | {} |
| Marinha do Brasil CHM | 0/80 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 80/80 | 0.7 | * | {"eventos": 807, "m7": 1, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798730813000, "even |
| USGS feed 1 h (latencia) | 80/80 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798730760000, "evento_mais_recente_min": 33.4} |
| PTWC Atom (tsunami.gov) | 80/80 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 80/80 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 80/80 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 80/80 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 80/80 | 0.3 | * | {"alertas": 658, "tipos": 33, "de_interesse": {"Flood Advisory": 12, "Flood Warning": 62, "Flood Watch": 30, "Wind Advisory": 29, "Hurricane Force Wind Warning" |
| Meteoalarm Alemanha (CAP) | 72/80 | 10.1 | não | {"alertas": 202} |
| INMET Alert-AS (RSS) | 70/80 | 2.4 | não | {"itens": 101, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempest |
| WMO SWIC (json) | 79/80 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 78/78 | 3.4 | não | {"arquivos": 4881, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261229", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1593506"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261229", "atraso_dias": 2, "tamanho_bytes": "11196381", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 502, "erro": "HTTP 502"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-31T07:59:59Z", "atraso_h": 4.7, "arquivos_listados": 384}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.11, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/365/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/364/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

