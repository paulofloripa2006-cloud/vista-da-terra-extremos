# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-29T21:19:24Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 79 | sucesso: 79 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.9 min, p90 13.2 min
- Última execução: 5232 estações | com temperatura 5182 | com rajada 581 | com neve 130 | SPECI 199 | com precipitação 286
- Formato lido: csv | linhas no cache 5232 | observações únicas 5232
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 24.6 min, p90 44.8 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3177, Europa 860, America do Sul 346, Asia 291, Africa 217, Oriente Medio 147, Oceania 68, Asia Norte/Siberia 37, America Central/Caribe 30, Asia Central 29, Antartida 28, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5490
- Estações que emitiram SPECI no período: 1939

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 61/61; globalbroker.inmet.gov.br 57/61; gb.wis.cma.cn 60/61; wis2globalbroker.nws.noaa.gov 0/61
- Escutas bem-sucedidas: 61 de 61
- Última escuta (20.0 min via globalbroker.meteo.fr): 4117 mensagens únicas, 2921 estações distintas, 79 centros publicadores
- Subtópicos: synop 3565, ship 534, wind-profile-radar 18
- Latência (pubtime − datetime): mediana 5.9 min, p90 20.1 min
- Por região (estações da última escuta): America do Norte 1190, Europa 785, Africa 404, America do Sul 195, Asia 171, Oriente Medio 94, Oceania 52, Asia Central 18, America Central/Caribe 5, Asia Norte/Siberia 4, Antartida 3
- Estações WIS2 distintas acumuladas: 7244
- Amostra BUFR SYNOP: baixados 20, decodificados 20; presença: temperatura 20, tmax_tmin 20, rajada 20, neve 20, precipitacao 20, tempo_presente 20
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 74/74 | 0.2 | não | {"estacoes": 806, "com_onda": 125, "com_rajada": 505, "ate_3h": 806, "idade_med_min": 49.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 74/74 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 74/74 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 74/74 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 74/74 | 0.5 | * | {"sistemas": 2, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 74/74 | 2.1 | não | {} |
| Meteo-France La Reuniao | 69/74 | 1.0 | não | {} |
| BoM ciclones | 0/74 | 0.1 | não | HTTP 403 |
| Fiji Met | 74/74 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/74 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 74/74 | 0.7 | * | {"eventos": 919, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 74/74 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798579095000, "evento_mais_recente_min": 7.8} |
| PTWC Atom (tsunami.gov) | 74/74 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 74/74 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 74/74 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 74/74 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 74/74 | 0.3 | * | {"alertas": 690, "tipos": 36, "de_interesse": {"Coastal Flood Advisory": 9, "Flood Advisory": 5, "Wind Advisory": 23, "Flood Warning": 82, "Blizzard Warning": 6 |
| Meteoalarm Alemanha (CAP) | 66/74 | 10.5 | não | {"alertas": 162} |
| INMET Alert-AS (RSS) | 64/74 | 2.4 | não | {"itens": 99, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Baixa Um |
| WMO SWIC (json) | 73/74 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 72/72 | 3.4 | não | {"arquivos": 4899, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

