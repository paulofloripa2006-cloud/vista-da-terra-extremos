# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-18T16:22:31Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 31 | sucesso: 31 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.4 min, p90 13.4 min
- Última execução: 5299 estações | com temperatura 5255 | com rajada 300 | com neve 172 | SPECI 191 | com precipitação 220
- Formato lido: csv | linhas no cache 5299 | observações únicas 5299
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 24.0 min, p90 37.1 min (medianas das execuções)
- Estações distintas vistas no período: 5614
- Por região (última execução): America do Norte 3161, Europa 882, America do Sul 354, Asia 317, Africa 232, Oriente Medio 152, Oceania 69, Asia Norte/Siberia 41, America Central/Caribe 32, Asia Central 30, Antartida 27, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 1, 40-70: 6, >130: 5539
- Estações que emitiram SPECI no período: 1481

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 24/24; globalbroker.inmet.gov.br 24/24; gb.wis.cma.cn 24/24; wis2globalbroker.nws.noaa.gov 0/24
- Escutas bem-sucedidas: 24 de 24
- Última escuta (20.0 min via globalbroker.meteo.fr): 5994 mensagens únicas, 3011 estações distintas, 60 centros publicadores
- Subtópicos: synop 5155, ship 661, temp 156, wind-profile-radar 20, temp-ship 2
- Latência (pubtime − datetime): mediana 19.9 min, p90 28.1 min
- Por região (estações da última escuta): America do Sul 663, Asia 555, Europa 554, America do Norte 432, Oriente Medio 287, Asia Norte/Siberia 225, Asia Central 195, Africa 80, America Central/Caribe 8, ? 4, Oceania 4, Antartida 4
- Estações WIS2 distintas acumuladas: 6809
- Amostra BUFR SYNOP: baixados 18, decodificados 18; presença: temperatura 18, tmax_tmin 18, rajada 18, neve 18, precipitacao 18, tempo_presente 18
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 30/30 | 0.2 | não | {"estacoes": 801, "com_onda": 195, "com_rajada": 506, "ate_3h": 800, "idade_med_min": 34.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 30/30 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 30/30 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 30/30 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 30/30 | 0.4 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 30/30 | 2.1 | não | {} |
| Meteo-France La Reuniao | 29/30 | 0.9 | não | {} |
| BoM ciclones | 0/30 | 0.1 | não | HTTP 403 |
| Fiji Met | 30/30 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/30 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 30/30 | 0.8 | * | {"eventos": 935, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 30/30 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797610920000, "evento_mais_recente_min": 8.9} |
| PTWC Atom (tsunami.gov) | 30/30 | 0.1 | não | {"itens": 0, "titulos": []} |
| NTWC Atom (tsunami.gov) | 30/30 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 30/30 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 30/30 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 30/30 | 0.3 | * | {"alertas": 439, "tipos": 28, "de_interesse": {"Freeze Warning": 1, "Flood Warning": 20, "Flood Advisory": 1, "High Wind Watch": 5, "Coastal Flood Advisory": 9, |
| Meteoalarm Alemanha (CAP) | 22/30 | 16.6 | não | {"alertas": 153} |
| INMET Alert-AS (RSS) | 26/30 | 2.5 | não | {"itens": 89, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 30/30 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 28/28 | 3.4 | não | {"arquivos": 4865, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261216", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1598397"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261216", "atraso_dias": 2, "tamanho_bytes": "11018442", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-18T05:59:59Z", "atraso_h": 4.8, "arquivos_listados": 360}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.32, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/352/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/351/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

