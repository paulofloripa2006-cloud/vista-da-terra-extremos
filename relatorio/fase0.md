# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-31T06:48:07Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 84 | sucesso: 84 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.3 min, p90 13.2 min
- Última execução: 5002 estações | com temperatura 4963 | com rajada 390 | com neve 137 | SPECI 230 | com precipitação 293
- Formato lido: csv | linhas no cache 5002 | observações únicas 5002
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.4 min, p90 45.3 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3115, Europa 794, Asia 355, America do Sul 242, Africa 173, Oriente Medio 141, Oceania 75, Asia Norte/Siberia 37, Asia Central 29, America Central/Caribe 26, Antartida 13, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5522
- Estações que emitiram SPECI no período: 1966

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 66/66; globalbroker.inmet.gov.br 62/66; gb.wis.cma.cn 65/66; wis2globalbroker.nws.noaa.gov 0/66
- Escutas bem-sucedidas: 66 de 66
- Última escuta (20.0 min via globalbroker.meteo.fr): 2461 mensagens únicas, 1685 estações distintas, 22 centros publicadores
- Subtópicos: synop 1902, ship 558, wind-profile-radar 1
- Latência (pubtime − datetime): mediana 30.4 min, p90 50.1 min
- Por região (estações da última escuta): America do Sul 895, America do Norte 483, Europa 159, America Central/Caribe 40, Asia Central 35, Asia Norte/Siberia 30, Africa 23, Oriente Medio 16, Asia 4
- Estações WIS2 distintas acumuladas: 7261
- Amostra BUFR SYNOP: baixados 15, decodificados 15; presença: temperatura 15, tmax_tmin 14, rajada 15, neve 14, precipitacao 14, tempo_presente 14
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 79/79 | 0.2 | não | {"estacoes": 797, "com_onda": 134, "com_rajada": 501, "ate_3h": 797, "idade_med_min": 48.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 79/79 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 79/79 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 79/79 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 79/79 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 79/79 | 2.1 | não | {} |
| Meteo-France La Reuniao | 74/79 | 1.0 | não | {} |
| BoM ciclones | 0/79 | 0.1 | não | HTTP 403 |
| Fiji Met | 79/79 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/79 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 79/79 | 0.7 | * | {"eventos": 801, "m7": 1, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798699672000, "even |
| USGS feed 1 h (latencia) | 79/79 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798699641000, "evento_mais_recente_min": 14.9} |
| PTWC Atom (tsunami.gov) | 79/79 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 79/79 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 79/79 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 79/79 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 79/79 | 0.3 | * | {"alertas": 670, "tipos": 36, "de_interesse": {"Wind Advisory": 20, "Flood Warning": 66, "Flood Watch": 28, "High Wind Watch": 14, "Blizzard Warning": 6, "Flash |
| Meteoalarm Alemanha (CAP) | 71/79 | 10.1 | não | {"alertas": 162} |
| INMET Alert-AS (RSS) | 69/79 | 2.4 | não | {"itens": 96, "titulos": ["Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Tempesta |
| WMO SWIC (json) | 78/79 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 77/77 | 3.4 | não | {"arquivos": 4896, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

