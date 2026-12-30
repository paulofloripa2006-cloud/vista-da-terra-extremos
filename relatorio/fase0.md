# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-30T23:46:20Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 83 | sucesso: 83 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.5 min, p90 13.2 min
- Última execução: 5119 estações | com temperatura 5080 | com rajada 675 | com neve 137 | SPECI 268 | com precipitação 214
- Formato lido: csv | linhas no cache 5119 | observações únicas 5119
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 25.8 min, p90 44.8 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3164, Europa 830, America do Sul 340, Asia 269, Africa 189, Oriente Medio 142, Oceania 71, Asia Norte/Siberia 38, America Central/Caribe 30, Asia Central 29, Antartida 15, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5523
- Estações que emitiram SPECI no período: 1960

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 65/65; globalbroker.inmet.gov.br 61/65; gb.wis.cma.cn 64/65; wis2globalbroker.nws.noaa.gov 0/65
- Escutas bem-sucedidas: 65 de 65
- Última escuta (20.0 min via globalbroker.meteo.fr): 4689 mensagens únicas, 2544 estações distintas, 64 centros publicadores
- Subtópicos: synop 3981, ship 689, wind-profile-radar 17, temp 2
- Latência (pubtime − datetime): mediana 13.9 min, p90 25.1 min
- Por região (estações da última escuta): Europa 765, Asia 511, America do Norte 352, Oriente Medio 279, Asia Central 177, Asia Norte/Siberia 169, America do Sul 161, Africa 72, Oceania 53, Antartida 3, America Central/Caribe 2
- Estações WIS2 distintas acumuladas: 7259
- Amostra BUFR SYNOP: baixados 22, decodificados 22; presença: temperatura 22, tmax_tmin 22, rajada 22, neve 22, precipitacao 22, tempo_presente 22
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 78/78 | 0.2 | não | {"estacoes": 785, "com_onda": 129, "com_rajada": 498, "ate_3h": 784, "idade_med_min": 70.0, "por_regiao": {"Asia": 19, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 78/78 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 78/78 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 78/78 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 78/78 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 78/78 | 2.1 | não | {} |
| Meteo-France La Reuniao | 73/78 | 1.0 | não | {} |
| BoM ciclones | 0/78 | 0.1 | não | HTTP 403 |
| Fiji Met | 78/78 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/78 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 78/78 | 0.7 | * | {"eventos": 917, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 78/78 | 0.0 | * | {"eventos": 8, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798674321000, "evento_mais_recente_min": 12.2} |
| PTWC Atom (tsunami.gov) | 78/78 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 78/78 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 78/78 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 78/78 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 78/78 | 0.3 | * | {"alertas": 748, "tipos": 33, "de_interesse": {"Wind Advisory": 34, "Flood Advisory": 11, "Coastal Flood Advisory": 12, "Flood Watch": 28, "Cold Weather Advisor |
| Meteoalarm Alemanha (CAP) | 70/78 | 10.1 | não | {"alertas": 171} |
| INMET Alert-AS (RSS) | 68/78 | 2.4 | não | {"itens": 102, "titulos": ["Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Tempest |
| WMO SWIC (json) | 77/78 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 76/76 | 3.4 | não | {"arquivos": 4874, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261228", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1595502"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261228", "atraso_dias": 2, "tamanho_bytes": "11197681", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-30T06:59:59Z", "atraso_h": 5.2, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.3, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/364/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/363/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

