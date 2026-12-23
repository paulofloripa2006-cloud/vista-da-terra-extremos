# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-23T17:57:46Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 54 | sucesso: 54 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.4 min
- Última execução: 5325 estações | com temperatura 5278 | com rajada 1000 | com neve 245 | SPECI 154 | com precipitação 792
- Formato lido: csv | linhas no cache 5325 | observações únicas 5325
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.5 min, p90 41.0 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3189, Europa 887, America do Sul 349, Asia 322, Africa 221, Oriente Medio 158, Oceania 69, Asia Norte/Siberia 39, Asia Central 31, America Central/Caribe 30, Antartida 28, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5589
- Estações que emitiram SPECI no período: 1795

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 42/42; globalbroker.inmet.gov.br 41/42; gb.wis.cma.cn 42/42; wis2globalbroker.nws.noaa.gov 0/42
- Escutas bem-sucedidas: 42 de 42
- Última escuta (20.0 min via globalbroker.meteo.fr): 3087 mensagens únicas, 2103 estações distintas, 40 centros publicadores
- Subtópicos: synop 2619, ship 465, wind-profile-radar 3
- Latência (pubtime − datetime): mediana 5.6 min, p90 50.2 min
- Por região (estações da última escuta): America do Norte 1016, America do Sul 408, Asia Norte/Siberia 212, Europa 160, Africa 152, Asia 98, America Central/Caribe 42, Oriente Medio 8, Asia Central 4, Antartida 2, Oceania 1
- Estações WIS2 distintas acumuladas: 7092
- Amostra BUFR SYNOP: baixados 19, decodificados 19; presença: temperatura 19, tmax_tmin 19, rajada 19, neve 19, precipitacao 19, tempo_presente 19
  - Falhas: URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)>; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 51/51 | 0.2 | não | {"estacoes": 804, "com_onda": 184, "com_rajada": 504, "ate_3h": 804, "idade_med_min": 57.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 51/51 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 51/51 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 51/51 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 51/51 | 0.6 | * | {"sistemas": 3, "ultimo_registro": "2026-12-20 00:00:00", "amostra": [["BERTRAND", "SI"], ["YANI", "SP"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 51/51 | 2.1 | não | {} |
| Meteo-France La Reuniao | 48/51 | 1.0 | não | {} |
| BoM ciclones | 0/51 | 0.1 | não | HTTP 403 |
| Fiji Met | 51/51 | 5.6 | não | {} |
| Marinha do Brasil CHM | 0/51 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 51/51 | 0.7 | * | {"eventos": 937, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 51/51 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798048627000, "evento_mais_recente_min": 5.4} |
| PTWC Atom (tsunami.gov) | 51/51 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 51/51 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 51/51 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 51/51 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 51/51 | 0.3 | * | {"alertas": 937, "tipos": 44, "de_interesse": {"Blizzard Warning": 7, "High Wind Warning": 22, "Flash Flood Warning": 14, "Wind Advisory": 57, "Flood Warning":  |
| Meteoalarm Alemanha (CAP) | 43/51 | 12.6 | não | {"alertas": 174} |
| INMET Alert-AS (RSS) | 42/51 | 2.4 | não | {"itens": 96, "titulos": ["Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Tempesta |
| WMO SWIC (json) | 50/51 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 49/49 | 3.4 | não | {"arquivos": 4887, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

