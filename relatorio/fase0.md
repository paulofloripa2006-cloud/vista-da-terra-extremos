# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-12T20:35:28Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 7 | sucesso: 7 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.3 min, p90 12.4 min
- Última execução: 5172 estações | com temperatura 5122 | com rajada 1137 | com neve 244 | SPECI 159 | com precipitação 201
- Formato lido: csv | linhas no cache 5172 | observações únicas 5172
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 6.0 min, p90 10.3 min (medianas das execuções)
- Estações distintas vistas no período: 5233
- Por região (última execução): America do Norte 3180, Europa 844, America do Sul 322, Asia 280, Africa 217, Oriente Medio 142, Oceania 71, Asia Norte/Siberia 37, America Central/Caribe 30, Asia Central 29, Antartida 18, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 496, 40-70: 2, <20min: 42
- Estações que emitiram SPECI no período: 318

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 4/4; globalbroker.inmet.gov.br 4/4; gb.wis.cma.cn 4/4; wis2globalbroker.nws.noaa.gov 0/4
- Escutas bem-sucedidas: 4 de 4
- Última escuta (20.0 min via globalbroker.meteo.fr): 4335 mensagens únicas, 1938 estações distintas, 45 centros publicadores
- Subtópicos: synop 3768, ship 567
- Latência (pubtime − datetime): mediana 5.2 min, p90 50.1 min
- Por região (estações da última escuta): America do Norte 1058, America do Sul 420, Europa 227, Africa 130, Asia 49, America Central/Caribe 45, Asia Central 4, Asia Norte/Siberia 4, Oceania 1
- Estações WIS2 distintas acumuladas: 5192
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: HTTP 403; HTTP 403; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 8/8 | 0.2 | não | {"estacoes": 818, "com_onda": 159, "com_rajada": 519, "ate_3h": 818, "idade_med_min": 47.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 8/8 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 8/8 | 0.4 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 8/8 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 8/8 | 0.4 | * | {"sistemas": 3, "ultimo_registro": "2026-12-10 00:00:00", "amostra": [["BERTRAND", "SI"], ["XAVIER", "SP"], ["KAANI", "NI"]]} |
| IMD RSMC Nova Delhi | 8/8 | 2.0 | não | {} |
| Meteo-France La Reuniao | 8/8 | 1.0 | não | {} |
| BoM ciclones | 0/8 | 0.2 | não | HTTP 403 |
| Fiji Met | 8/8 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/8 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 8/8 | 0.5 | * | {"eventos": 967, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179710768 |
| USGS feed 1 h (latencia) | 8/8 | 0.0 | * | {"eventos": 6, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797107667000, "evento_mais_recente_min": 14.3} |
| PTWC Atom (tsunami.gov) | 8/8 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 8/8 | 0.1 | não | {"itens": 1, "titulos": ["45 miles E of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 8/8 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 8/8 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 8/8 | 0.3 | * | {"alertas": 628, "tipos": 27, "de_interesse": {"Wind Advisory": 26, "Cold Weather Advisory": 4, "Freeze Warning": 3, "High Wind Warning": 8, "Coastal Flood Watc |
| Meteoalarm Alemanha (CAP) | 6/8 | 50.2 | não | {"alertas": 459} |
| INMET Alert-AS (RSS) | 8/8 | 2.3 | não | {"itens": 87, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 8/8 | 0.5 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 6/6 | 3.3 | não | {"arquivos": 4871, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261211", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1571569"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261211", "atraso_dias": 1, "tamanho_bytes": "11039388", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": null, "erro": "TimeoutError: The read operation timed out"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-12T13:59:59Z", "atraso_h": 5.3, "arquivos_listados": 456}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.03, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/346/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/345/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

