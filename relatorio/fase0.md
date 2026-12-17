# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-17T13:26:29Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 25 | sucesso: 25 (100.0%)
- Atraso do agendamento do GitHub: mediana 10.8 min, p90 13.5 min
- Última execução: 5083 estações | com temperatura 5038 | com rajada 336 | com neve 210 | SPECI 264 | com precipitação 191
- Formato lido: csv | linhas no cache 5083 | observações únicas 5083
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 19.8 min, p90 27.1 min (medianas das execuções)
- Estações distintas vistas no período: 5605
- Por região (última execução): America do Norte 2984, Europa 891, Asia 408, Africa 252, America do Sul 200, Oriente Medio 160, Oceania 69, Asia Norte/Siberia 41, Asia Central 32, Antartida 27, America Central/Caribe 17, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 242, 40-70: 236, 70-130: 2, <20min: 1, >130: 4935
- Estações que emitiram SPECI no período: 1332

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 20/20; globalbroker.inmet.gov.br 20/20; gb.wis.cma.cn 20/20; wis2globalbroker.nws.noaa.gov 0/20
- Escutas bem-sucedidas: 20 de 20
- Última escuta (20.0 min via globalbroker.meteo.fr): 4597 mensagens únicas, 2631 estações distintas, 59 centros publicadores
- Subtópicos: synop 3754, ship 828, wind-profile-radar 14, temp 1
- Latência (pubtime − datetime): mediana 11.4 min, p90 40.5 min
- Por região (estações da última escuta): America do Norte 635, Asia Norte/Siberia 503, Europa 451, Asia 307, Africa 238, Asia Central 186, America do Sul 149, Oriente Medio 94, Oceania 52, America Central/Caribe 13, Antartida 3
- Estações WIS2 distintas acumuladas: 6644
- Amostra BUFR SYNOP: baixados 20, decodificados 20; presença: temperatura 20, tmax_tmin 20, rajada 20, neve 20, precipitacao 20, tempo_presente 20
  - Falhas: HTTP 403; URLError: <urlopen error timed out>; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 25/25 | 0.2 | não | {"estacoes": 812, "com_onda": 178, "com_rajada": 485, "ate_3h": 812, "idade_med_min": 56.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 25/25 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 25/25 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 25/25 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 25/25 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 25/25 | 2.1 | não | {} |
| Meteo-France La Reuniao | 24/25 | 0.9 | não | {} |
| BoM ciclones | 0/25 | 0.1 | não | HTTP 403 |
| Fiji Met | 25/25 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/25 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 25/25 | 0.8 | * | {"eventos": 942, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179751396 |
| USGS feed 1 h (latencia) | 25/25 | 0.0 | * | {"eventos": 7, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797513957000, "evento_mais_recente_min": 9.9} |
| PTWC Atom (tsunami.gov) | 25/25 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 25/25 | 0.1 | não | {"itens": 1, "titulos": ["45 miles NW of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 25/25 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 25/25 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 25/25 | 0.3 | * | {"alertas": 591, "tipos": 29, "de_interesse": {"Flood Warning": 24, "Brisk Wind Advisory": 6, "Wind Advisory": 4, "High Wind Watch": 11, "Flood Watch": 1, "Bliz |
| Meteoalarm Alemanha (CAP) | 17/25 | 24.1 | não | {"alertas": 204} |
| INMET Alert-AS (RSS) | 21/25 | 2.4 | não | {"itens": 85, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempesta |
| WMO SWIC (json) | 25/25 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 23/23 | 3.4 | não | {"arquivos": 4904, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261215", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1596143"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261215", "atraso_dias": 2, "tamanho_bytes": "11050508", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-17T05:59:59Z", "atraso_h": 5.2, "arquivos_listados": 360}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.02, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/351/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/350/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

