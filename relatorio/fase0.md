# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-19T21:29:12Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 37 | sucesso: 37 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.3 min, p90 13.2 min
- Última execução: 5166 estações | com temperatura 5125 | com rajada 693 | com neve 204 | SPECI 196 | com precipitação 303
- Formato lido: csv | linhas no cache 5166 | observações únicas 5166
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 41.0 min (medianas das execuções)
- Estações distintas vistas no período: 5622
- Por região (última execução): America do Norte 3172, Europa 849, America do Sul 332, Asia 260, Africa 217, Oriente Medio 148, Oceania 68, Asia Norte/Siberia 36, Asia Central 29, Antartida 27, America Central/Caribe 26, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 40-70: 1, >130: 5565
- Estações que emitiram SPECI no período: 1555

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 29/29; globalbroker.inmet.gov.br 29/29; gb.wis.cma.cn 29/29; wis2globalbroker.nws.noaa.gov 0/29
- Escutas bem-sucedidas: 29 de 29
- Última escuta (20.0 min via globalbroker.meteo.fr): 3713 mensagens únicas, 2525 estações distintas, 71 centros publicadores
- Subtópicos: synop 2980, ship 710, wind-profile-radar 20, temp 3
- Latência (pubtime − datetime): mediana 10.8 min, p90 25.1 min
- Por região (estações da última escuta): Europa 756, America do Sul 655, America do Norte 419, Africa 309, Asia 227, Oriente Medio 85, Oceania 50, Asia Central 16, America Central/Caribe 5, Antartida 3
- Estações WIS2 distintas acumuladas: 6894
- Amostra BUFR SYNOP: baixados 13, decodificados 13; presença: temperatura 13, tmax_tmin 13, rajada 13, neve 13, precipitacao 13, tempo_presente 13
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; HTTP 403; URLError: <urlopen error timed out>; HTTP 502

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 36/36 | 0.2 | não | {"estacoes": 821, "com_onda": 177, "com_rajada": 518, "ate_3h": 821, "idade_med_min": 41.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 36/36 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 36/36 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 36/36 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 36/36 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 36/36 | 2.0 | não | {} |
| Meteo-France La Reuniao | 35/36 | 0.9 | não | {} |
| BoM ciclones | 0/36 | 0.1 | não | HTTP 403 |
| Fiji Met | 36/36 | 5.5 | não | {} |
| Marinha do Brasil CHM | 0/36 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 36/36 | 0.8 | * | {"eventos": 934, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 36/36 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797715733000, "evento_mais_recente_min": 12.2} |
| PTWC Atom (tsunami.gov) | 36/36 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 36/36 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 36/36 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 36/36 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 36/36 | 0.3 | * | {"alertas": 669, "tipos": 31, "de_interesse": {"Wind Advisory": 17, "High Wind Watch": 7, "High Wind Warning": 24, "Coastal Flood Advisory": 9, "Coastal Flood W |
| Meteoalarm Alemanha (CAP) | 28/36 | 14.4 | não | {"alertas": 112} |
| INMET Alert-AS (RSS) | 32/36 | 2.4 | não | {"itens": 89, "titulos": ["Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempe |
| WMO SWIC (json) | 35/36 | 0.5 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 34/34 | 3.4 | não | {"arquivos": 4852, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

