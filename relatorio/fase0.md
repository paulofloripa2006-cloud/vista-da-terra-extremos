# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-30T01:57:13Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 80 | sucesso: 80 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.8 min, p90 13.2 min
- Última execução: 5024 estações | com temperatura 4984 | com rajada 443 | com neve 151 | SPECI 232 | com precipitação 197
- Formato lido: csv | linhas no cache 5024 | observações únicas 5024
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 25.1 min, p90 45.3 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3128, Europa 793, Asia 334, America do Sul 267, Africa 173, Oriente Medio 129, Oceania 76, Asia Norte/Siberia 40, Asia Central 29, Antartida 27, America Central/Caribe 26, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5492
- Estações que emitiram SPECI no período: 1942

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 62/62; globalbroker.inmet.gov.br 58/62; gb.wis.cma.cn 61/62; wis2globalbroker.nws.noaa.gov 0/62
- Escutas bem-sucedidas: 62 de 62
- Última escuta (20.0 min via globalbroker.meteo.fr): 1751 mensagens únicas, 805 estações distintas, 33 centros publicadores
- Subtópicos: synop 1211, ship 536, wind-profile-radar 4
- Latência (pubtime − datetime): mediana 20.0 min, p90 30.5 min
- Por região (estações da última escuta): America do Norte 298, Europa 158, America do Sul 136, Africa 125, Asia 59, Asia Central 14, America Central/Caribe 10, Oceania 3, Antartida 1, Asia Norte/Siberia 1
- Estações WIS2 distintas acumuladas: 7247
- Amostra BUFR SYNOP: baixados 13, decodificados 13; presença: temperatura 13, tmax_tmin 13, rajada 13, neve 13, precipitacao 13, tempo_presente 13
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 75/75 | 0.2 | não | {"estacoes": 765, "com_onda": 156, "com_rajada": 504, "ate_3h": 764, "idade_med_min": 57.0, "por_regiao": {"Asia": 21, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 75/75 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 75/75 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 75/75 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 75/75 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 75/75 | 2.1 | não | {} |
| Meteo-France La Reuniao | 70/75 | 1.0 | não | {} |
| BoM ciclones | 0/75 | 0.1 | não | HTTP 403 |
| Fiji Met | 75/75 | 5.6 | não | {} |
| Marinha do Brasil CHM | 0/75 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 75/75 | 0.7 | * | {"eventos": 888, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 75/75 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798595775000, "evento_mais_recente_min": 4.4} |
| PTWC Atom (tsunami.gov) | 75/75 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 75/75 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 75/75 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 75/75 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 75/75 | 0.3 | * | {"alertas": 840, "tipos": 35, "de_interesse": {"High Wind Warning": 6, "Wind Advisory": 23, "Flood Warning": 88, "Coastal Flood Advisory": 13, "Coastal Flood Wa |
| Meteoalarm Alemanha (CAP) | 67/75 | 10.2 | não | {"alertas": 138} |
| INMET Alert-AS (RSS) | 65/75 | 2.4 | não | {"itens": 93, "titulos": ["Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Onda  |
| WMO SWIC (json) | 74/75 | 0.7 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 73/73 | 3.4 | não | {"arquivos": 4877, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

