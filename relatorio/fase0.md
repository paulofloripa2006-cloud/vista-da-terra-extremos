# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2027-01-01T11:25:14Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 89 | sucesso: 89 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.5 min, p90 13.2 min
- Última execução: 5052 estações | com temperatura 5001 | com rajada 228 | com neve 167 | SPECI 285 | com precipitação 174
- Formato lido: csv | linhas no cache 5052 | observações únicas 5052
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 44.8 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 2999, Europa 864, Asia 402, America do Sul 230, Africa 230, Oriente Medio 153, Oceania 71, Asia Norte/Siberia 39, Asia Central 32, America Central/Caribe 19, Antartida 11, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5546
- Estações que emitiram SPECI no período: 1992

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 69/69; globalbroker.inmet.gov.br 65/69; gb.wis.cma.cn 68/69; wis2globalbroker.nws.noaa.gov 0/69
- Escutas bem-sucedidas: 69 de 69
- Última escuta (20.0 min via globalbroker.meteo.fr): 4373 mensagens únicas, 2570 estações distintas, 72 centros publicadores
- Subtópicos: synop 3763, ship 588, wind-profile-radar 16, temp 6
- Latência (pubtime − datetime): mediana 6.0 min, p90 17.0 min
- Por região (estações da última escuta): America do Norte 1129, Europa 776, Africa 296, Asia 166, America do Sul 115, Oceania 50, Asia Central 12, Antartida 10, America Central/Caribe 8, Asia Norte/Siberia 5, Oriente Medio 3
- Estações WIS2 distintas acumuladas: 7271
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 83/83 | 0.2 | não | {"estacoes": 796, "com_onda": 175, "com_rajada": 505, "ate_3h": 795, "idade_med_min": 55.0, "por_regiao": {"Africa": 1, "Asia": 19, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 83/83 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 83/83 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 83/83 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 83/83 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 83/83 | 2.1 | não | {} |
| Meteo-France La Reuniao | 78/83 | 1.0 | não | {} |
| BoM ciclones | 0/83 | 0.1 | não | HTTP 403 |
| Fiji Met | 83/83 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/83 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 83/83 | 0.7 | * | {"eventos": 781, "m7": 1, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798802693000, "even |
| USGS feed 1 h (latencia) | 83/83 | 0.0 | * | {"eventos": 6, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798802661000, "evento_mais_recente_min": 2.2} |
| PTWC Atom (tsunami.gov) | 83/83 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 83/83 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 83/83 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 83/83 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 83/83 | 0.3 | * | {"alertas": 543, "tipos": 39, "de_interesse": {"Flood Advisory": 11, "Flash Flood Warning": 1, "Wind Advisory": 22, "Cold Weather Advisory": 2, "Blizzard Warnin |
| Meteoalarm Alemanha (CAP) | 75/83 | 10.1 | não | {"alertas": 286} |
| INMET Alert-AS (RSS) | 73/83 | 2.4 | não | {"itens": 94, "titulos": ["Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempesta |
| WMO SWIC (json) | 82/83 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 81/81 | 3.4 | não | {"arquivos": 4902, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

