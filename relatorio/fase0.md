# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-19T13:22:53Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 35 | sucesso: 35 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.4 min, p90 13.4 min
- Última execução: 5091 estações | com temperatura 5043 | com rajada 286 | com neve 179 | SPECI 198 | com precipitação 183
- Formato lido: csv | linhas no cache 5091 | observações únicas 5091
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 25.4 min, p90 40.4 min (medianas das execuções)
- Estações distintas vistas no período: 5620
- Por região (última execução): America do Norte 3015, Europa 878, Asia 404, Africa 245, America do Sul 202, Oriente Medio 160, Oceania 69, Asia Norte/Siberia 41, Asia Central 32, Antartida 25, America Central/Caribe 18, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 40-70: 2, >130: 5561
- Estações que emitiram SPECI no período: 1523

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 27/27; globalbroker.inmet.gov.br 27/27; gb.wis.cma.cn 27/27; wis2globalbroker.nws.noaa.gov 0/27
- Escutas bem-sucedidas: 27 de 27
- Última escuta (20.0 min via globalbroker.meteo.fr): 6259 mensagens únicas, 3559 estações distintas, 82 centros publicadores
- Subtópicos: synop 5492, ship 745, wind-profile-radar 21, temp 1
- Latência (pubtime − datetime): mediana 10.3 min, p90 50.1 min
- Por região (estações da última escuta): America do Norte 1170, Europa 800, America do Sul 548, Asia 393, Africa 366, Oriente Medio 117, Oceania 51, America Central/Caribe 50, Asia Central 46, Antartida 9, Asia Norte/Siberia 9
- Estações WIS2 distintas acumuladas: 6876
- Amostra BUFR SYNOP: baixados 16, decodificados 16; presença: temperatura 16, tmax_tmin 16, rajada 16, neve 16, precipitacao 16, tempo_presente 16
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)>; URLError: <urlopen error timed out>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 34/34 | 0.2 | não | {"estacoes": 814, "com_onda": 196, "com_rajada": 513, "ate_3h": 814, "idade_med_min": 34.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 34/34 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 34/34 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 34/34 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 34/34 | 0.4 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 34/34 | 2.1 | não | {} |
| Meteo-France La Reuniao | 33/34 | 0.9 | não | {} |
| BoM ciclones | 0/34 | 0.1 | não | HTTP 403 |
| Fiji Met | 34/34 | 5.5 | não | {} |
| Marinha do Brasil CHM | 0/34 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 34/34 | 0.7 | * | {"eventos": 914, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 34/34 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797686516000, "evento_mais_recente_min": 4.7} |
| PTWC Atom (tsunami.gov) | 34/34 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 34/34 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 34/34 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 34/34 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 34/34 | 0.3 | * | {"alertas": 663, "tipos": 31, "de_interesse": {"Flood Warning": 19, "High Wind Watch": 5, "High Wind Warning": 18, "Wind Advisory": 14, "Brisk Wind Advisory": 1 |
| Meteoalarm Alemanha (CAP) | 26/34 | 14.9 | não | {"alertas": 111} |
| INMET Alert-AS (RSS) | 30/34 | 2.5 | não | {"itens": 89, "titulos": ["Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempe |
| WMO SWIC (json) | 33/34 | 0.5 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 32/32 | 3.4 | não | {"arquivos": 4850, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261217", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1614961"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261217", "atraso_dias": 2, "tamanho_bytes": "11077306", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-19T04:59:59Z", "atraso_h": 5.3, "arquivos_listados": 348}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.02, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/353/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/352/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

