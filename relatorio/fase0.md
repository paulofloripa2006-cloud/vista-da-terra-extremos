# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-12T23:56:23Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 15 | sucesso: 15 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.9 min, p90 13.5 min
- Última execução: 4985 estações | com temperatura 4945 | com rajada 717 | com neve 256 | SPECI 301 | com precipitação 259
- Formato lido: csv | linhas no cache 4985 | observações únicas 4985
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 10.9 min, p90 13.4 min (medianas das execuções)
- Estações distintas vistas no período: 5311
- Por região (última execução): America do Norte 3118, Europa 794, Asia 336, America do Sul 250, Africa 173, Oriente Medio 125, Oceania 73, Asia Norte/Siberia 38, Asia Central 28, America Central/Caribe 28, Antartida 21, ? 1
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 1610, 40-70: 3368, 70-130: 55, <20min: 66, >130: 2
- Estações que emitiram SPECI no período: 627

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 10/10; globalbroker.inmet.gov.br 10/10; gb.wis.cma.cn 10/10; wis2globalbroker.nws.noaa.gov 0/10
- Escutas bem-sucedidas: 10 de 10
- Última escuta (20.0 min via globalbroker.meteo.fr): 5654 mensagens únicas, 2748 estações distintas, 80 centros publicadores
- Subtópicos: synop 4663, ship 990, wind-profile-radar 1
- Latência (pubtime − datetime): mediana 5.5 min, p90 20.8 min
- Por região (estações da última escuta): America do Norte 1055, Europa 769, Africa 348, Asia 280, America do Sul 121, Oriente Medio 85, Oceania 51, Asia Norte/Siberia 24, Asia Central 8, America Central/Caribe 5, Antartida 2
- Estações WIS2 distintas acumuladas: 6070
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 15/15 | 0.2 | não | {"estacoes": 813, "com_onda": 181, "com_rajada": 513, "ate_3h": 813, "idade_med_min": 55.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 15/15 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 15/15 | 0.4 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 15/15 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 15/15 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-10 00:00:00", "amostra": [["BERTRAND", "SI"], ["XAVIER", "SP"], ["KAANI", "NI"]]} |
| IMD RSMC Nova Delhi | 15/15 | 2.1 | não | {} |
| Meteo-France La Reuniao | 15/15 | 0.9 | não | {} |
| BoM ciclones | 0/15 | 0.1 | não | HTTP 403 |
| Fiji Met | 15/15 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/15 | 0.1 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 15/15 | 0.6 | * | {"eventos": 973, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179711970 |
| USGS feed 1 h (latencia) | 15/15 | 0.0 | * | {"eventos": 6, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797119666000, "evento_mais_recente_min": 5.0} |
| PTWC Atom (tsunami.gov) | 15/15 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 15/15 | 0.1 | não | {"itens": 1, "titulos": ["45 miles E of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 15/15 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 15/15 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 15/15 | 0.3 | * | {"alertas": 712, "tipos": 29, "de_interesse": {"Wind Advisory": 23, "Freeze Warning": 3, "Cold Weather Advisory": 5, "Flood Watch": 1, "Coastal Flood Advisory": |
| Meteoalarm Alemanha (CAP) | 9/15 | 41.3 | não | {"alertas": 465} |
| INMET Alert-AS (RSS) | 14/15 | 2.3 | não | {"itens": 87, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 15/15 | 0.5 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 13/13 | 3.4 | não | {"arquivos": 4897, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261211", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1571569"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261211", "atraso_dias": 1, "tamanho_bytes": "11039388", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": null, "erro": "TimeoutError: The read operation timed out"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-12T17:59:59Z", "atraso_h": 4.9, "arquivos_listados": 504}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.03, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/346/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/345/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

