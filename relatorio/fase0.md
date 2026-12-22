# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-22T16:57:15Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 50 | sucesso: 50 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.9 min, p90 13.4 min
- Última execução: 5312 estações | com temperatura 5261 | com rajada 643 | com neve 197 | SPECI 302 | com precipitação 217
- Formato lido: csv | linhas no cache 5312 | observações únicas 5312
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.8 min, p90 41.1 min (medianas das execuções)
- Estações distintas vistas no período: 5627
- Por região (última execução): America do Norte 3208, Europa 879, America do Sul 356, Asia 314, Africa 203, Oriente Medio 152, Oceania 70, Asia Norte/Siberia 40, America Central/Caribe 32, Asia Central 30, Antartida 26, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5578
- Estações que emitiram SPECI no período: 1733

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 39/39; globalbroker.inmet.gov.br 38/39; gb.wis.cma.cn 39/39; wis2globalbroker.nws.noaa.gov 0/39
- Escutas bem-sucedidas: 39 de 39
- Última escuta (20.0 min via globalbroker.meteo.fr): 2773 mensagens únicas, 1902 estações distintas, 40 centros publicadores
- Subtópicos: synop 2337, ship 407, temp 27, wind-profile 1, wind-profile-radar 1
- Latência (pubtime − datetime): mediana 5.6 min, p90 50.2 min
- Por região (estações da última escuta): America do Norte 1157, America do Sul 385, Europa 161, Africa 113, America Central/Caribe 43, Asia 22, Asia Norte/Siberia 10, Asia Central 5, Oriente Medio 4, ? 2
- Estações WIS2 distintas acumuladas: 7047
- Amostra BUFR SYNOP: baixados 21, decodificados 21; presença: temperatura 21, tmax_tmin 21, rajada 21, neve 20, precipitacao 20, tempo_presente 21
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 47/47 | 0.2 | não | {"estacoes": 805, "com_onda": 125, "com_rajada": 509, "ate_3h": 805, "idade_med_min": 39.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 47/47 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 47/47 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 47/47 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 47/47 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 47/47 | 2.1 | não | {} |
| Meteo-France La Reuniao | 44/47 | 1.0 | não | {} |
| BoM ciclones | 0/47 | 0.1 | não | HTTP 403 |
| Fiji Met | 47/47 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/47 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 47/47 | 0.7 | * | {"eventos": 920, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 47/47 | 0.0 | * | {"eventos": 2, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797958618000, "evento_mais_recente_min": 5.2} |
| PTWC Atom (tsunami.gov) | 47/47 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 47/47 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 47/47 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 47/47 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 47/47 | 0.3 | * | {"alertas": 805, "tipos": 36, "de_interesse": {"Extreme Cold Warning": 6, "Flood Warning": 14, "Flood Advisory": 2, "Cold Weather Advisory": 25, "Flood Watch":  |
| Meteoalarm Alemanha (CAP) | 39/47 | 12.7 | não | {"alertas": 138} |
| INMET Alert-AS (RSS) | 39/47 | 2.4 | não | {"itens": 89, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 46/47 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 45/45 | 3.4 | não | {"arquivos": 4937, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261220", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1592884"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261220", "atraso_dias": 2, "tamanho_bytes": "11114491", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 503, "erro": "HTTP 503"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-22T06:59:59Z", "atraso_h": 5.0, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.03, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/356/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/355/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

