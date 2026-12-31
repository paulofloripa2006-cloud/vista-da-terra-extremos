# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-31T21:57:25Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 87 | sucesso: 87 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.2 min, p90 13.2 min
- Última execução: 5060 estações | com temperatura 5019 | com rajada 438 | com neve 161 | SPECI 189 | com precipitação 192
- Formato lido: csv | linhas no cache 5060 | observações únicas 5060
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 44.8 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3135, Europa 813, America do Sul 330, Asia 287, Africa 179, Oriente Medio 142, Oceania 68, Asia Norte/Siberia 35, Asia Central 29, America Central/Caribe 27, Antartida 13, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5544
- Estações que emitiram SPECI no período: 1983

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 68/68; globalbroker.inmet.gov.br 64/68; gb.wis.cma.cn 67/68; wis2globalbroker.nws.noaa.gov 0/68
- Escutas bem-sucedidas: 68 de 68
- Última escuta (20.0 min via globalbroker.meteo.fr): 4500 mensagens únicas, 2764 estações distintas, 59 centros publicadores
- Subtópicos: synop 3858, ship 624, wind-profile-radar 18
- Latência (pubtime − datetime): mediana 21.4 min, p90 50.1 min
- Por região (estações da última escuta): Europa 514, America do Sul 497, America do Norte 447, Asia 367, Asia Norte/Siberia 273, Oriente Medio 221, Asia Central 215, Africa 172, America Central/Caribe 52, Oceania 5, Antartida 1
- Estações WIS2 distintas acumuladas: 7268
- Amostra BUFR SYNOP: baixados 19, decodificados 19; presença: temperatura 19, tmax_tmin 19, rajada 19, neve 19, precipitacao 19, tempo_presente 19
  - Falhas: HTTP 401; HTTP 403; URLError: <urlopen error timed out>; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 81/81 | 0.2 | não | {"estacoes": 806, "com_onda": 184, "com_rajada": 494, "ate_3h": 806, "idade_med_min": 57.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 81/81 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 81/81 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 81/81 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 81/81 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 81/81 | 2.1 | não | {} |
| Meteo-France La Reuniao | 76/81 | 1.0 | não | {} |
| BoM ciclones | 0/81 | 0.1 | não | HTTP 403 |
| Fiji Met | 81/81 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/81 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 81/81 | 0.7 | * | {"eventos": 812, "m7": 1, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798754222000, "even |
| USGS feed 1 h (latencia) | 81/81 | 0.0 | * | {"eventos": 4, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798754220000, "evento_mais_recente_min": 17.0} |
| PTWC Atom (tsunami.gov) | 81/81 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 81/81 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 81/81 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 81/81 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 81/81 | 0.3 | * | {"alertas": 625, "tipos": 34, "de_interesse": {"Coastal Flood Advisory": 9, "Flood Advisory": 9, "Wind Advisory": 22, "Blizzard Warning": 6, "Flood Warning": 58 |
| Meteoalarm Alemanha (CAP) | 73/81 | 10.1 | não | {"alertas": 260} |
| INMET Alert-AS (RSS) | 71/81 | 2.4 | não | {"itens": 101, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempest |
| WMO SWIC (json) | 80/81 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 79/79 | 3.4 | não | {"arquivos": 4886, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

