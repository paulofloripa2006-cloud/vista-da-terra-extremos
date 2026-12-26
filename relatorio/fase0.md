# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-26T07:23:47Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 65 | sucesso: 65 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.4 min
- Última execução: 4996 estações | com temperatura 4957 | com rajada 626 | com neve 171 | SPECI 89 | com precipitação 115
- Formato lido: csv | linhas no cache 4996 | observações únicas 4996
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 25.3 min, p90 42.1 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3061, Europa 798, Asia 412, America do Sul 209, Africa 175, Oriente Medio 152, Oceania 70, Asia Norte/Siberia 40, Asia Central 32, Antartida 24, America Central/Caribe 21, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5579
- Estações que emitiram SPECI no período: 1896

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 50/50; globalbroker.inmet.gov.br 49/50; gb.wis.cma.cn 49/50; wis2globalbroker.nws.noaa.gov 0/50
- Escutas bem-sucedidas: 50 de 50
- Última escuta (20.0 min via globalbroker.meteo.fr): 3824 mensagens únicas, 2408 estações distintas, 83 centros publicadores
- Subtópicos: synop 2861, ship 617, temp 327, wind-profile-radar 18, wind-profile 1
- Latência (pubtime − datetime): mediana 9.3 min, p90 65.8 min
- Por região (estações da última escuta): America do Norte 945, Europa 613, Africa 365, America do Sul 161, Asia 118, Oriente Medio 98, Oceania 53, Asia Norte/Siberia 28, Asia Central 15, America Central/Caribe 5, Antartida 4, ? 3
- Estações WIS2 distintas acumuladas: 7176
- Amostra BUFR SYNOP: baixados 20, decodificados 20; presença: temperatura 20, tmax_tmin 20, rajada 20, neve 19, precipitacao 19, tempo_presente 20
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 61/61 | 0.2 | não | {"estacoes": 762, "com_onda": 119, "com_rajada": 499, "ate_3h": 761, "idade_med_min": 53.0, "por_regiao": {"Africa": 1, "Asia": 19, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 61/61 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 61/61 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 61/61 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 61/61 | 0.6 | * | {"sistemas": 2, "ultimo_registro": "2026-12-24 00:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 61/61 | 2.1 | não | {} |
| Meteo-France La Reuniao | 57/61 | 1.0 | não | {} |
| BoM ciclones | 0/61 | 0.1 | não | HTTP 403 |
| Fiji Met | 61/61 | 5.6 | não | {} |
| Marinha do Brasil CHM | 0/61 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 61/61 | 0.6 | * | {"eventos": 912, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 61/61 | 0.0 | * | {"eventos": 7, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798269799000, "evento_mais_recente_min": 6.3} |
| PTWC Atom (tsunami.gov) | 61/61 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 61/61 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 61/61 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 61/61 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 61/61 | 0.3 | * | {"alertas": 631, "tipos": 38, "de_interesse": {"Wind Advisory": 25, "High Wind Warning": 12, "Flood Warning": 107, "Flood Advisory": 8, "Flash Flood Warning": 1 |
| Meteoalarm Alemanha (CAP) | 53/61 | 11.1 | não | {"alertas": 156} |
| INMET Alert-AS (RSS) | 51/61 | 2.4 | não | {"itens": 99, "titulos": ["Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tem |
| WMO SWIC (json) | 60/61 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 59/59 | 3.4 | não | {"arquivos": 4973, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

