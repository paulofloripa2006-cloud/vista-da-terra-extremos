# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-24T11:41:10Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 57 | sucesso: 57 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.3 min
- Última execução: 5003 estações | com temperatura 4952 | com rajada 1126 | com neve 260 | SPECI 279 | com precipitação 659
- Formato lido: csv | linhas no cache 5003 | observações únicas 5003
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 41.3 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3028, Europa 849, Asia 411, Africa 206, America do Sul 167, Oriente Medio 153, Oceania 73, Asia Norte/Siberia 41, Asia Central 31, Antartida 26, America Central/Caribe 16, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5587
- Estações que emitiram SPECI no período: 1836

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 45/45; globalbroker.inmet.gov.br 44/45; gb.wis.cma.cn 45/45; wis2globalbroker.nws.noaa.gov 0/45
- Escutas bem-sucedidas: 45 de 45
- Última escuta (20.0 min via globalbroker.meteo.fr): 4311 mensagens únicas, 3126 estações distintas, 77 centros publicadores
- Subtópicos: synop 3707, ship 586, wind-profile-radar 18
- Latência (pubtime − datetime): mediana 8.8 min, p90 20.5 min
- Por região (estações da última escuta): America do Norte 1075, America do Sul 680, Europa 635, Africa 385, Asia 182, Oriente Medio 91, Oceania 51, Asia Central 15, America Central/Caribe 5, Asia Norte/Siberia 4, Antartida 3
- Estações WIS2 distintas acumuladas: 7126
- Amostra BUFR SYNOP: baixados 10, decodificados 10; presença: temperatura 10, tmax_tmin 10, rajada 10, neve 10, precipitacao 10, tempo_presente 10
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 54/54 | 0.2 | não | {"estacoes": 790, "com_onda": 127, "com_rajada": 499, "ate_3h": 790, "idade_med_min": 41.0, "por_regiao": {"Asia": 19, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 54/54 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 54/54 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 54/54 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 54/54 | 0.6 | * | {"sistemas": 3, "ultimo_registro": "2026-12-20 00:00:00", "amostra": [["BERTRAND", "SI"], ["YANI", "SP"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 54/54 | 2.1 | não | {} |
| Meteo-France La Reuniao | 50/54 | 1.0 | não | {} |
| BoM ciclones | 0/54 | 0.1 | não | HTTP 403 |
| Fiji Met | 54/54 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/54 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 54/54 | 0.6 | * | {"eventos": 927, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 54/54 | 0.0 | * | {"eventos": 11, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798112400000, "evento_mais_recente_min": 10.5} |
| PTWC Atom (tsunami.gov) | 54/54 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 54/54 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 54/54 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 54/54 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 54/54 | 0.3 | * | {"alertas": 906, "tipos": 43, "de_interesse": {"Lake Wind Advisory": 3, "High Wind Warning": 22, "Wind Advisory": 41, "Blizzard Warning": 6, "Flood Warning": 93 |
| Meteoalarm Alemanha (CAP) | 46/54 | 12.1 | não | {"alertas": 174} |
| INMET Alert-AS (RSS) | 44/54 | 2.4 | não | {"itens": 95, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Acumulad |
| WMO SWIC (json) | 53/54 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 52/52 | 3.4 | não | {"arquivos": 4944, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261221", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1588763"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261221", "atraso_dias": 2, "tamanho_bytes": "11144183", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": null, "erro": "URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1011)>"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-23T06:59:59Z", "atraso_h": 4.8, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.21, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/357/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/356/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

