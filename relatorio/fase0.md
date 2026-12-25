# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-25T20:38:42Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 63 | sucesso: 63 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.4 min
- Última execução: 4967 estações | com temperatura 4924 | com rajada 1316 | com neve 175 | SPECI 121 | com precipitação 168
- Formato lido: csv | linhas no cache 4967 | observações únicas 4967
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 25.3 min, p90 41.3 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3136, Europa 807, Asia 274, America do Sul 268, Africa 179, Oriente Medio 134, Oceania 64, Asia Norte/Siberia 36, Asia Central 29, Antartida 19, America Central/Caribe 19, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5580
- Estações que emitiram SPECI no período: 1885

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 49/49; globalbroker.inmet.gov.br 48/49; gb.wis.cma.cn 49/49; wis2globalbroker.nws.noaa.gov 0/49
- Escutas bem-sucedidas: 49 de 49
- Última escuta (20.0 min via globalbroker.meteo.fr): 2528 mensagens únicas, 1652 estações distintas, 34 centros publicadores
- Subtópicos: synop 1997, ship 506, temp 21, wind-profile-radar 3, wind-profile 1
- Latência (pubtime − datetime): mediana 28.7 min, p90 45.0 min
- Por região (estações da última escuta): America do Norte 596, Asia Norte/Siberia 381, Asia 194, Europa 166, Africa 135, America do Sul 78, Asia Central 64, Oriente Medio 29, America Central/Caribe 9
- Estações WIS2 distintas acumuladas: 7171
- Amostra BUFR SYNOP: baixados 21, decodificados 21; presença: temperatura 21, tmax_tmin 21, rajada 21, neve 21, precipitacao 21, tempo_presente 21
  - Falhas: HTTP 401; HTTP 403; HTTP 403; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 59/59 | 0.2 | não | {"estacoes": 807, "com_onda": 121, "com_rajada": 513, "ate_3h": 806, "idade_med_min": 50.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 59/59 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 59/59 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 59/59 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 59/59 | 0.6 | * | {"sistemas": 3, "ultimo_registro": "2026-12-20 12:00:00", "amostra": [["BERTRAND", "SI"], ["YANI", "SP"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 59/59 | 2.1 | não | {} |
| Meteo-France La Reuniao | 55/59 | 1.0 | não | {} |
| BoM ciclones | 0/59 | 0.1 | não | HTTP 403 |
| Fiji Met | 59/59 | 5.6 | não | {} |
| Marinha do Brasil CHM | 0/59 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 59/59 | 0.6 | * | {"eventos": 925, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 59/59 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798231045000, "evento_mais_recente_min": 11.3} |
| PTWC Atom (tsunami.gov) | 59/59 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 59/59 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 59/59 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 59/59 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 59/59 | 0.3 | * | {"alertas": 655, "tipos": 35, "de_interesse": {"Flood Warning": 129, "Wind Advisory": 13, "Cold Weather Advisory": 2, "Freeze Warning": 4, "Coastal Flood Adviso |
| Meteoalarm Alemanha (CAP) | 51/59 | 11.7 | não | {"alertas": 167} |
| INMET Alert-AS (RSS) | 49/59 | 2.4 | não | {"itens": 106, "titulos": ["Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Te |
| WMO SWIC (json) | 58/59 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 57/57 | 3.4 | não | {"arquivos": 4951, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261223", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1583402"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261223", "atraso_dias": 2, "tamanho_bytes": "11164468", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": null, "erro": "TimeoutError: The read operation timed out"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-25T06:59:59Z", "atraso_h": 4.7, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.15, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/359/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/358/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

