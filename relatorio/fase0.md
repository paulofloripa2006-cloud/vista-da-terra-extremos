# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-26T23:45:36Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 68 | sucesso: 68 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.6 min, p90 13.3 min
- Última execução: 5057 estações | com temperatura 5011 | com rajada 923 | com neve 148 | SPECI 169 | com precipitação 145
- Formato lido: csv | linhas no cache 5057 | observações únicas 5057
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.5 min, p90 43.3 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3148, Europa 818, America do Sul 311, Asia 279, Africa 169, Oriente Medio 139, Oceania 70, Asia Norte/Siberia 37, Asia Central 29, America Central/Caribe 28, Antartida 27, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5542
- Estações que emitiram SPECI no período: 1912

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 53/53; globalbroker.inmet.gov.br 51/53; gb.wis.cma.cn 52/53; wis2globalbroker.nws.noaa.gov 0/53
- Escutas bem-sucedidas: 53 de 53
- Última escuta (20.0 min via globalbroker.meteo.fr): 2544 mensagens únicas, 1737 estações distintas, 32 centros publicadores
- Subtópicos: synop 1990, ship 551, wind-profile-radar 3
- Latência (pubtime − datetime): mediana 31.1 min, p90 50.1 min
- Por região (estações da última escuta): America do Norte 572, America do Sul 394, Asia Norte/Siberia 339, Europa 160, Africa 106, Asia 59, Asia Central 41, America Central/Caribe 41, Oriente Medio 25
- Estações WIS2 distintas acumuladas: 7187
- Amostra BUFR SYNOP: baixados 20, decodificados 20; presença: temperatura 20, tmax_tmin 18, rajada 20, neve 19, precipitacao 19, tempo_presente 19
  - Falhas: HTTP 403; HTTP 403; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 64/64 | 0.2 | não | {"estacoes": 793, "com_onda": 126, "com_rajada": 503, "ate_3h": 793, "idade_med_min": 45.0, "por_regiao": {"Asia": 19, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 64/64 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 64/64 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 64/64 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 64/64 | 0.6 | * | {"sistemas": 2, "ultimo_registro": "2026-12-24 00:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 64/64 | 2.1 | não | {} |
| Meteo-France La Reuniao | 59/64 | 1.0 | não | {} |
| BoM ciclones | 0/64 | 0.1 | não | HTTP 403 |
| Fiji Met | 64/64 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/64 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 64/64 | 0.6 | * | {"eventos": 928, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 64/64 | 0.0 | * | {"eventos": 8, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798328700000, "evento_mais_recente_min": 7.8} |
| PTWC Atom (tsunami.gov) | 64/64 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 64/64 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 64/64 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 64/64 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 64/64 | 0.3 | * | {"alertas": 711, "tipos": 34, "de_interesse": {"Flood Warning": 75, "Wind Advisory": 13, "High Wind Warning": 5, "Flood Advisory": 11, "Coastal Flood Watch": 13 |
| Meteoalarm Alemanha (CAP) | 56/64 | 10.9 | não | {"alertas": 198} |
| INMET Alert-AS (RSS) | 54/64 | 2.4 | não | {"itens": 105, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Te |
| WMO SWIC (json) | 63/64 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 62/62 | 3.4 | não | {"arquivos": 4917, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261224", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1592166"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261224", "atraso_dias": 2, "tamanho_bytes": "11169059", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-26T05:59:59Z", "atraso_h": 5.2, "arquivos_listados": 360}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.11, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/360/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/359/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

