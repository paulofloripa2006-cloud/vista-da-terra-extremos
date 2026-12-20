# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-20T06:36:06Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 40 | sucesso: 40 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.2 min, p90 13.2 min
- Última execução: 5029 estações | com temperatura 4987 | com rajada 274 | com neve 172 | SPECI 152 | com precipitação 154
- Formato lido: csv | linhas no cache 5029 | observações únicas 5029
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.8 min, p90 41.0 min (medianas das execuções)
- Estações distintas vistas no período: 5623
- Por região (última execução): America do Norte 3025, Europa 815, Asia 410, Africa 222, America do Sul 207, Oriente Medio 158, Oceania 73, Asia Norte/Siberia 40, Asia Central 32, Antartida 25, America Central/Caribe 20, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5570
- Estações que emitiram SPECI no período: 1582

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 31/31; globalbroker.inmet.gov.br 31/31; gb.wis.cma.cn 31/31; wis2globalbroker.nws.noaa.gov 0/31
- Escutas bem-sucedidas: 31 de 31
- Última escuta (20.0 min via globalbroker.meteo.fr): 3476 mensagens únicas, 2324 estações distintas, 61 centros publicadores
- Subtópicos: synop 2787, ship 670, wind-profile-radar 19
- Latência (pubtime − datetime): mediana 10.9 min, p90 23.2 min
- Por região (estações da última escuta): Europa 655, America do Sul 645, America do Norte 329, Africa 302, Asia 226, Oriente Medio 91, Oceania 53, Asia Central 17, Antartida 3, America Central/Caribe 2, Asia Norte/Siberia 1
- Estações WIS2 distintas acumuladas: 6909
- Amostra BUFR SYNOP: baixados 16, decodificados 16; presença: temperatura 16, tmax_tmin 16, rajada 16, neve 16, precipitacao 16, tempo_presente 16
  - Falhas: HTTP 403; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 38/38 | 0.2 | não | {"estacoes": 793, "com_onda": 132, "com_rajada": 507, "ate_3h": 793, "idade_med_min": 47.0, "por_regiao": {"Asia": 17, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 38/38 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 38/38 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 38/38 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 38/38 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 38/38 | 2.1 | não | {} |
| Meteo-France La Reuniao | 35/38 | 1.0 | não | {} |
| BoM ciclones | 0/38 | 0.1 | não | HTTP 403 |
| Fiji Met | 38/38 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/38 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 38/38 | 0.8 | * | {"eventos": 913, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 38/38 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797748531000, "evento_mais_recente_min": 15.2} |
| PTWC Atom (tsunami.gov) | 38/38 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 38/38 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 38/38 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 38/38 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 38/38 | 0.3 | * | {"alertas": 611, "tipos": 32, "de_interesse": {"Wind Advisory": 32, "High Wind Watch": 8, "Coastal Flood Advisory": 10, "Coastal Flood Warning": 1, "High Wind W |
| Meteoalarm Alemanha (CAP) | 30/38 | 14.0 | não | {"alertas": 89} |
| INMET Alert-AS (RSS) | 33/38 | 2.4 | não | {"itens": 79, "titulos": ["Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempe |
| WMO SWIC (json) | 37/38 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 36/36 | 3.4 | não | {"arquivos": 4860, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

