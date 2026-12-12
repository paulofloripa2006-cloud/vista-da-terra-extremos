# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-12T21:00:10Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 10 | sucesso: 10 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.9 min, p90 13.4 min
- Última execução: 5022 estações | com temperatura 4979 | com rajada 1060 | com neve 244 | SPECI 147 | com precipitação 282
- Formato lido: csv | linhas no cache 5022 | observações únicas 5022
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 7.2 min, p90 12.2 min (medianas das execuções)
- Estações distintas vistas no período: 5253
- Por região (última execução): America do Norte 3167, Europa 819, Asia 275, America do Sul 264, Africa 176, Oriente Medio 134, Oceania 70, Asia Norte/Siberia 37, Asia Central 29, America Central/Caribe 26, Antartida 23, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 1696, 40-70: 1693, 70-130: 7, <20min: 90
- Estações que emitiram SPECI no período: 454

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 5/5; globalbroker.inmet.gov.br 5/5; gb.wis.cma.cn 5/5; wis2globalbroker.nws.noaa.gov 0/5
- Escutas bem-sucedidas: 5 de 5
- Última escuta (20.0 min via globalbroker.meteo.fr): 2696 mensagens únicas, 1706 estações distintas, 45 centros publicadores
- Subtópicos: synop 2192, ship 504
- Latência (pubtime − datetime): mediana 17.7 min, p90 50.1 min
- Por região (estações da última escuta): America do Norte 501, America do Sul 422, Europa 224, Asia 166, Asia Norte/Siberia 106, Africa 79, Asia Central 60, America Central/Caribe 52, Oceania 49, Oriente Medio 47
- Estações WIS2 distintas acumuladas: 5302
- Amostra BUFR SYNOP: baixados 16, decodificados 16; presença: temperatura 16, tmax_tmin 13, rajada 16, neve 13, precipitacao 13, tempo_presente 13
  - Falhas: HTTP 403; HTTP 403; HTTP 403; URLError: <urlopen error timed out>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 10/10 | 0.2 | não | {"estacoes": 818, "com_onda": 200, "com_rajada": 521, "ate_3h": 818, "idade_med_min": 59.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 10/10 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 10/10 | 0.4 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 10/10 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 10/10 | 0.4 | * | {"sistemas": 3, "ultimo_registro": "2026-12-10 00:00:00", "amostra": [["BERTRAND", "SI"], ["XAVIER", "SP"], ["KAANI", "NI"]]} |
| IMD RSMC Nova Delhi | 10/10 | 2.1 | não | {} |
| Meteo-France La Reuniao | 10/10 | 0.9 | não | {} |
| BoM ciclones | 0/10 | 0.1 | não | HTTP 403 |
| Fiji Met | 10/10 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/10 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 10/10 | 0.5 | * | {"eventos": 969, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179710912 |
| USGS feed 1 h (latencia) | 10/10 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797109107000, "evento_mais_recente_min": 20.9} |
| PTWC Atom (tsunami.gov) | 10/10 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 10/10 | 0.1 | não | {"itens": 1, "titulos": ["45 miles E of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 10/10 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 10/10 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 10/10 | 0.3 | * | {"alertas": 613, "tipos": 25, "de_interesse": {"Wind Advisory": 26, "Cold Weather Advisory": 4, "Freeze Warning": 3, "High Wind Warning": 8, "Coastal Flood Watc |
| Meteoalarm Alemanha (CAP) | 7/10 | 48.8 | não | {"alertas": 468} |
| INMET Alert-AS (RSS) | 9/10 | 2.3 | não | {"itens": 87, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 10/10 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 8/8 | 3.4 | não | {"arquivos": 4887, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261211", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1571569"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261211", "atraso_dias": 1, "tamanho_bytes": "11039388", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": null, "erro": "TimeoutError: The read operation timed out"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-12T15:59:59Z", "atraso_h": 4.9, "arquivos_listados": 480}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.26, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/346/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/345/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

