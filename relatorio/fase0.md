# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-17T06:08:50Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 24 | sucesso: 24 (100.0%)
- Atraso do agendamento do GitHub: mediana 10.9 min, p90 13.5 min
- Última execução: 2572 estações | com temperatura 2559 | com rajada 175 | com neve 105 | SPECI 89 | com precipitação 46
- Formato lido: csv | linhas no cache 2572 | observações únicas 2572
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 16.4 min, p90 21.4 min (medianas das execuções)
- Estações distintas vistas no período: 5596
- Por região (última execução): America do Norte 812, Europa 752, Asia 376, America do Sul 203, Africa 145, Oriente Medio 135, Oceania 38, Asia Norte/Siberia 36, Asia Central 28, Antartida 25, America Central/Caribe 20, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 444, 40-70: 250, 70-130: 2, <20min: 1, >130: 4643
- Estações que emitiram SPECI no período: 1288

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 19/19; globalbroker.inmet.gov.br 19/19; gb.wis.cma.cn 19/19; wis2globalbroker.nws.noaa.gov 0/19
- Escutas bem-sucedidas: 19 de 19
- Última escuta (20.0 min via globalbroker.meteo.fr): 1907 mensagens únicas, 1059 estações distintas, 50 centros publicadores
- Subtópicos: synop 1434, ship 451, temp 20, wind-profile-radar 2
- Latência (pubtime − datetime): mediana 10.3 min, p90 50.2 min
- Por região (estações da última escuta): America do Sul 387, Europa 293, America do Norte 132, Africa 129, Asia 51, America Central/Caribe 45, Asia Norte/Siberia 9, Asia Central 5, Oriente Medio 4, ? 2, Antartida 1, Oceania 1
- Estações WIS2 distintas acumuladas: 6589
- Amostra BUFR SYNOP: baixados 16, decodificados 16; presença: temperatura 16, tmax_tmin 16, rajada 16, neve 16, precipitacao 16, tempo_presente 16
  - Falhas: HTTP 403; HTTP 403; URLError: <urlopen error timed out>; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 24/24 | 0.2 | não | {"estacoes": 811, "com_onda": 127, "com_rajada": 515, "ate_3h": 811, "idade_med_min": 36.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 24/24 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 24/24 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 24/24 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 24/24 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 24/24 | 2.1 | não | {} |
| Meteo-France La Reuniao | 23/24 | 0.9 | não | {} |
| BoM ciclones | 0/24 | 0.1 | não | HTTP 403 |
| Fiji Met | 24/24 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/24 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 24/24 | 0.8 | * | {"eventos": 930, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179748765 |
| USGS feed 1 h (latencia) | 24/24 | 0.0 | * | {"eventos": 6, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797487620000, "evento_mais_recente_min": 5.2} |
| PTWC Atom (tsunami.gov) | 24/24 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 24/24 | 0.1 | não | {"itens": 1, "titulos": ["45 miles NW of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 24/24 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 24/24 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 24/24 | 0.3 | * | {"alertas": 503, "tipos": 28, "de_interesse": {"Cold Weather Advisory": 3, "Wind Advisory": 7, "Flood Warning": 25, "Blizzard Warning": 1, "Flood Advisory": 1,  |
| Meteoalarm Alemanha (CAP) | 16/24 | 24.1 | não | {"alertas": 200} |
| INMET Alert-AS (RSS) | 20/24 | 2.4 | não | {"itens": 85, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempesta |
| WMO SWIC (json) | 24/24 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 22/22 | 3.4 | não | {"arquivos": 4924, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261215", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1596143"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261215", "atraso_dias": 1, "tamanho_bytes": "11050508", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-16T10:59:59Z", "atraso_h": 4.6, "arquivos_listados": 420}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.11, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/350/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/349/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

