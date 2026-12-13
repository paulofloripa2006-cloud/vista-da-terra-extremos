# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-13T23:54:34Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 18 | sucesso: 18 (100.0%)
- Atraso do agendamento do GitHub: mediana 10.4 min, p90 13.4 min
- Última execução: 5086 estações | com temperatura 5040 | com rajada 498 | com neve 224 | SPECI 101 | com precipitação 481
- Formato lido: csv | linhas no cache 5086 | observações únicas 5086
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 12.5 min, p90 14.3 min (medianas das execuções)
- Estações distintas vistas no período: 5453
- Por região (última execução): America do Norte 3153, Europa 808, Asia 332, America do Sul 293, Africa 173, Oriente Medio 129, Oceania 76, Asia Norte/Siberia 38, Asia Central 29, America Central/Caribe 28, Antartida 25, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 1611, 40-70: 3387, 70-130: 45, <20min: 68, >130: 60
- Estações que emitiram SPECI no período: 797

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 13/13; globalbroker.inmet.gov.br 13/13; gb.wis.cma.cn 13/13; wis2globalbroker.nws.noaa.gov 0/13
- Escutas bem-sucedidas: 13 de 13
- Última escuta (20.0 min via globalbroker.meteo.fr): 7532 mensagens únicas, 3532 estações distintas, 82 centros publicadores
- Subtópicos: synop 6510, ship 1018, temp 2, wind-profile-radar 2
- Latência (pubtime − datetime): mediana 9.6 min, p90 19.8 min
- Por região (estações da última escuta): America do Norte 1096, Europa 853, America do Sul 614, Africa 377, Asia 361, Oriente Medio 116, Oceania 52, Asia Central 38, Asia Norte/Siberia 9, Antartida 8, America Central/Caribe 8
- Estações WIS2 distintas acumuladas: 6329
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: URLError: <urlopen error timed out>; HTTP 502; URLError: <urlopen error [Errno -5] No address associated with hostname>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 18/18 | 0.2 | não | {"estacoes": 810, "com_onda": 202, "com_rajada": 515, "ate_3h": 810, "idade_med_min": 54.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 18/18 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 18/18 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 18/18 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 18/18 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-10 00:00:00", "amostra": [["BERTRAND", "SI"], ["XAVIER", "SP"], ["KAANI", "NI"]]} |
| IMD RSMC Nova Delhi | 18/18 | 2.1 | não | {} |
| Meteo-France La Reuniao | 18/18 | 0.9 | não | {} |
| BoM ciclones | 0/18 | 0.1 | não | HTTP 403 |
| Fiji Met | 18/18 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/18 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 18/18 | 0.6 | * | {"eventos": 968, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179720604 |
| USGS feed 1 h (latencia) | 18/18 | 0.0 | * | {"eventos": 10, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797206007000, "evento_mais_recente_min": 2.9} |
| PTWC Atom (tsunami.gov) | 18/18 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 18/18 | 0.1 | não | {"itens": 1, "titulos": ["90 miles SE of Buldir I., Alaska"]} |
| Coletor proprio vulcoes.json | 18/18 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 18/18 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 18/18 | 0.3 | * | {"alertas": 693, "tipos": 32, "de_interesse": {"Flood Watch": 8, "Wind Advisory": 31, "Cold Weather Advisory": 6, "High Wind Warning": 11, "Freeze Warning": 6,  |
| Meteoalarm Alemanha (CAP) | 10/18 | 36.9 | não | {"alertas": 456} |
| INMET Alert-AS (RSS) | 16/18 | 2.3 | não | {"itens": 81, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempesta |
| WMO SWIC (json) | 18/18 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 16/16 | 3.4 | não | {"arquivos": 4890, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261212", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1586640"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261212", "atraso_dias": 1, "tamanho_bytes": "11029308", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-13T14:59:59Z", "atraso_h": 4.5, "arquivos_listados": 468}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.22, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/347/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/346/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

