# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-20T01:08:31Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 39 | sucesso: 39 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.2 min, p90 13.2 min
- Última execução: 5093 estações | com temperatura 5053 | com rajada 332 | com neve 166 | SPECI 91 | com precipitação 258
- Formato lido: csv | linhas no cache 5093 | observações únicas 5093
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 41.0 min (medianas das execuções)
- Estações distintas vistas no período: 5622
- Por região (última execução): America do Norte 3161, Europa 800, Asia 342, America do Sul 266, Africa 186, Oriente Medio 141, Oceania 73, Asia Norte/Siberia 38, Asia Central 29, Antartida 28, America Central/Caribe 27, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5566
- Estações que emitiram SPECI no período: 1568

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 30/30; globalbroker.inmet.gov.br 30/30; gb.wis.cma.cn 30/30; wis2globalbroker.nws.noaa.gov 0/30
- Escutas bem-sucedidas: 30 de 30
- Última escuta (20.0 min via globalbroker.meteo.fr): 3529 mensagens únicas, 2386 estações distintas, 61 centros publicadores
- Subtópicos: synop 3001, ship 493, temp 33, wind-profile-radar 2
- Latência (pubtime − datetime): mediana 5.7 min, p90 50.2 min
- Por região (estações da última escuta): America do Norte 1124, Europa 479, America do Sul 439, Africa 239, America Central/Caribe 51, Asia 35, Asia Norte/Siberia 10, Asia Central 5, Antartida 4
- Estações WIS2 distintas acumuladas: 6902
- Amostra BUFR SYNOP: baixados 19, decodificados 19; presença: temperatura 19, tmax_tmin 19, rajada 19, neve 19, precipitacao 19, tempo_presente 19
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403; HTTP 403; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 37/37 | 0.2 | não | {"estacoes": 774, "com_onda": 129, "com_rajada": 513, "ate_3h": 774, "idade_med_min": 36.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 37/37 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 37/37 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 37/37 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 37/37 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 37/37 | 2.1 | não | {} |
| Meteo-France La Reuniao | 35/37 | 0.9 | não | {} |
| BoM ciclones | 0/37 | 0.1 | não | HTTP 403 |
| Fiji Met | 37/37 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/37 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 37/37 | 0.8 | * | {"eventos": 905, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 37/37 | 0.0 | * | {"eventos": 10, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797728791000, "evento_mais_recente_min": 10.9} |
| PTWC Atom (tsunami.gov) | 37/37 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 37/37 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 37/37 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 37/37 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 37/37 | 0.3 | * | {"alertas": 768, "tipos": 32, "de_interesse": {"Flood Warning": 19, "Brisk Wind Advisory": 13, "Flood Watch": 2, "Wind Advisory": 17, "High Wind Watch": 7, "Hig |
| Meteoalarm Alemanha (CAP) | 29/37 | 14.3 | não | {"alertas": 88} |
| INMET Alert-AS (RSS) | 32/37 | 2.5 | não | {"itens": 89, "titulos": ["Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempe |
| WMO SWIC (json) | 36/37 | 0.5 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 35/35 | 3.4 | não | {"arquivos": 4881, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

