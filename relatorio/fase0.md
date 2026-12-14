# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-14T14:30:22Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 19 | sucesso: 19 (100.0%)
- Atraso do agendamento do GitHub: mediana 11.0 min, p90 13.4 min
- Última execução: 5051 estações | com temperatura 5002 | com rajada 465 | com neve 219 | SPECI 398 | com precipitação 581
- Formato lido: csv | linhas no cache 5051 | observações únicas 5051
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 13.4 min, p90 16.9 min (medianas das execuções)
- Estações distintas vistas no período: 5506
- Por região (última execução): America do Norte 3006, Europa 897, Asia 315, America do Sul 260, Africa 234, Oriente Medio 146, Oceania 70, Asia Norte/Siberia 41, Asia Central 32, Antartida 25, America Central/Caribe 23, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 1584, 40-70: 3330, 70-130: 26, <20min: 62, >130: 198
- Estações que emitiram SPECI no período: 997

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 14/14; globalbroker.inmet.gov.br 14/14; gb.wis.cma.cn 14/14; wis2globalbroker.nws.noaa.gov 0/14
- Escutas bem-sucedidas: 14 de 14
- Última escuta (20.0 min via globalbroker.meteo.fr): 4436 mensagens únicas, 2616 estações distintas, 75 centros publicadores
- Subtópicos: synop 3511, ship 540, temp 384, temp-ship 1
- Latência (pubtime − datetime): mediana 9.3 min, p90 64.9 min
- Por região (estações da última escuta): America do Norte 1038, Europa 702, America do Sul 452, Africa 226, Asia 107, America Central/Caribe 48, Asia Norte/Siberia 25, Oriente Medio 9, Asia Central 5, Antartida 2, Oceania 2
- Estações WIS2 distintas acumuladas: 6364
- Amostra BUFR SYNOP: baixados 16, decodificados 16; presença: temperatura 16, tmax_tmin 16, rajada 16, neve 16, precipitacao 16, tempo_presente 16
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 19/19 | 0.2 | não | {"estacoes": 817, "com_onda": 186, "com_rajada": 516, "ate_3h": 817, "idade_med_min": 42.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 19/19 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 19/19 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 19/19 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 19/19 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-10 00:00:00", "amostra": [["BERTRAND", "SI"], ["XAVIER", "SP"], ["KAANI", "NI"]]} |
| IMD RSMC Nova Delhi | 19/19 | 2.1 | não | {} |
| Meteo-France La Reuniao | 19/19 | 0.9 | não | {} |
| BoM ciclones | 0/19 | 0.1 | não | HTTP 403 |
| Fiji Met | 19/19 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/19 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 19/19 | 0.7 | * | {"eventos": 939, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179725859 |
| USGS feed 1 h (latencia) | 19/19 | 0.0 | * | {"eventos": 7, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797258560000, "evento_mais_recente_min": 7.7} |
| PTWC Atom (tsunami.gov) | 19/19 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 19/19 | 0.1 | não | {"itens": 1, "titulos": ["90 miles SE of Buldir I., Alaska"]} |
| Coletor proprio vulcoes.json | 19/19 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 19/19 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 19/19 | 0.3 | * | {"alertas": 674, "tipos": 36, "de_interesse": {"Flood Advisory": 10, "Coastal Flood Advisory": 12, "Flood Warning": 22, "Flash Flood Warning": 3, "Wind Advisory |
| Meteoalarm Alemanha (CAP) | 11/19 | 34.1 | não | {"alertas": 374} |
| INMET Alert-AS (RSS) | 17/19 | 2.3 | não | {"itens": 82, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Tem |
| WMO SWIC (json) | 19/19 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 17/17 | 3.4 | não | {"arquivos": 4860, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

