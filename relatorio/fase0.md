# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-24T23:35:30Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 59 | sucesso: 59 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.3 min
- Última execução: 5113 estações | com temperatura 5064 | com rajada 1499 | com neve 347 | SPECI 219 | com precipitação 628
- Formato lido: csv | linhas no cache 5113 | observações únicas 5113
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 41.3 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3152, Europa 815, America do Sul 348, Asia 284, Africa 176, Oriente Medio 141, Oceania 69, Asia Norte/Siberia 39, America Central/Caribe 32, Asia Central 29, Antartida 26, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5584
- Estações que emitiram SPECI no período: 1869

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 46/46; globalbroker.inmet.gov.br 45/46; gb.wis.cma.cn 46/46; wis2globalbroker.nws.noaa.gov 0/46
- Escutas bem-sucedidas: 46 de 46
- Última escuta (20.0 min via globalbroker.meteo.fr): 2364 mensagens únicas, 1551 estações distintas, 35 centros publicadores
- Subtópicos: synop 1800, ship 535, temp 23, wind-profile-radar 3, temp-ship 2, wind-profile 1
- Latência (pubtime − datetime): mediana 30.1 min, p90 45.0 min
- Por região (estações da última escuta): America do Norte 449, Asia Norte/Siberia 395, Asia 303, Europa 163, America do Sul 95, Asia Central 70, Africa 37, Oriente Medio 30, America Central/Caribe 8, Oceania 1
- Estações WIS2 distintas acumuladas: 7149
- Amostra BUFR SYNOP: baixados 21, decodificados 21; presença: temperatura 21, tmax_tmin 20, rajada 21, neve 21, precipitacao 21, tempo_presente 21
  - Falhas: HTTP 403; HTTP 403; HTTP 403; URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 56/56 | 0.2 | não | {"estacoes": 802, "com_onda": 126, "com_rajada": 513, "ate_3h": 799, "idade_med_min": 47.0, "por_regiao": {"Africa": 1, "Asia": 19, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 56/56 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 56/56 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 56/56 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 56/56 | 0.6 | * | {"sistemas": 3, "ultimo_registro": "2026-12-20 12:00:00", "amostra": [["BERTRAND", "SI"], ["YANI", "SP"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 56/56 | 2.1 | não | {} |
| Meteo-France La Reuniao | 52/56 | 1.0 | não | {} |
| BoM ciclones | 0/56 | 0.1 | não | HTTP 403 |
| Fiji Met | 56/56 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/56 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 56/56 | 0.6 | * | {"eventos": 945, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 56/56 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798155262000, "evento_mais_recente_min": 2.0} |
| PTWC Atom (tsunami.gov) | 56/56 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 56/56 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 56/56 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 56/56 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 56/56 | 0.3 | * | {"alertas": 872, "tipos": 40, "de_interesse": {"High Wind Watch": 8, "Wind Advisory": 22, "Flood Warning": 132, "Flash Flood Warning": 9, "High Wind Warning": 2 |
| Meteoalarm Alemanha (CAP) | 48/56 | 12.1 | não | {"alertas": 177} |
| INMET Alert-AS (RSS) | 46/56 | 2.4 | não | {"itens": 106, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Baixa Umidade. Se |
| WMO SWIC (json) | 55/56 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 54/54 | 3.4 | não | {"arquivos": 4937, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261222", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1587989"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261222", "atraso_dias": 2, "tamanho_bytes": "11169921", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-24T06:59:59Z", "atraso_h": 4.9, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.24, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/358/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/357/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

