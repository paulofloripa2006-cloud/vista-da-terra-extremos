# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-19T17:44:26Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 36 | sucesso: 36 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.4 min, p90 13.4 min
- Última execução: 5254 estações | com temperatura 5206 | com rajada 355 | com neve 220 | SPECI 201 | com precipitação 213
- Formato lido: csv | linhas no cache 5254 | observações únicas 5254
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.5 min, p90 41.0 min (medianas das execuções)
- Estações distintas vistas no período: 5620
- Por região (última execução): America do Norte 3168, Europa 876, America do Sul 327, Asia 319, Africa 213, Oriente Medio 158, Oceania 67, Asia Norte/Siberia 39, Asia Central 31, America Central/Caribe 28, Antartida 26, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 40-70: 1, >130: 5564
- Estações que emitiram SPECI no período: 1538

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 28/28; globalbroker.inmet.gov.br 28/28; gb.wis.cma.cn 28/28; wis2globalbroker.nws.noaa.gov 0/28
- Escutas bem-sucedidas: 28 de 28
- Última escuta (20.0 min via globalbroker.meteo.fr): 4925 mensagens únicas, 2687 estações distintas, 83 centros publicadores
- Subtópicos: synop 4270, ship 638, wind-profile-radar 16, temp 1
- Latência (pubtime − datetime): mediana 9.2 min, p90 15.9 min
- Por região (estações da última escuta): America do Norte 1158, Europa 760, Africa 385, Asia 190, America do Sul 107, Oceania 50, Asia Central 12, Asia Norte/Siberia 8, America Central/Caribe 8, Antartida 7, Oriente Medio 2
- Estações WIS2 distintas acumuladas: 6891
- Amostra BUFR SYNOP: baixados 15, decodificados 15; presença: temperatura 15, tmax_tmin 15, rajada 15, neve 15, precipitacao 15, tempo_presente 15
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 35/35 | 0.2 | não | {"estacoes": 808, "com_onda": 137, "com_rajada": 511, "ate_3h": 807, "idade_med_min": 44.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 35/35 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 35/35 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 35/35 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 35/35 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 35/35 | 2.1 | não | {} |
| Meteo-France La Reuniao | 34/35 | 0.9 | não | {} |
| BoM ciclones | 0/35 | 0.1 | não | HTTP 403 |
| Fiji Met | 35/35 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/35 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 35/35 | 0.8 | * | {"eventos": 925, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 35/35 | 0.0 | * | {"eventos": 8, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797702211000, "evento_mais_recente_min": 12.4} |
| PTWC Atom (tsunami.gov) | 35/35 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 35/35 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 35/35 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 35/35 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 35/35 | 0.3 | * | {"alertas": 617, "tipos": 31, "de_interesse": {"High Wind Watch": 5, "Wind Advisory": 15, "Flood Warning": 20, "Freeze Warning": 3, "Flood Advisory": 1, "High W |
| Meteoalarm Alemanha (CAP) | 27/35 | 14.6 | não | {"alertas": 111} |
| INMET Alert-AS (RSS) | 31/35 | 2.5 | não | {"itens": 89, "titulos": ["Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempe |
| WMO SWIC (json) | 34/35 | 0.5 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 33/33 | 3.4 | não | {"arquivos": 4868, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

