# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-17T22:54:05Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 27 | sucesso: 27 (100.0%)
- Atraso do agendamento do GitHub: mediana 10.8 min, p90 13.4 min
- Última execução: 5063 estações | com temperatura 5028 | com rajada 511 | com neve 213 | SPECI 186 | com precipitação 211
- Formato lido: csv | linhas no cache 5063 | observações únicas 5063
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 23.1 min, p90 33.9 min (medianas das execuções)
- Estações distintas vistas no período: 5608
- Por região (última execução): America do Norte 3190, Europa 826, America do Sul 297, Asia 248, Africa 175, Oriente Medio 137, Oceania 69, Asia Norte/Siberia 38, Asia Central 29, Antartida 28, America Central/Caribe 24, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 6, 40-70: 81, 70-130: 1, >130: 5399
- Estações que emitiram SPECI no período: 1402

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 22/22; globalbroker.inmet.gov.br 22/22; gb.wis.cma.cn 22/22; wis2globalbroker.nws.noaa.gov 0/22
- Escutas bem-sucedidas: 22 de 22
- Última escuta (20.0 min via globalbroker.meteo.fr): 4266 mensagens únicas, 2786 estações distintas, 79 centros publicadores
- Subtópicos: synop 3543, ship 704, wind-profile-radar 17, temp 2
- Latência (pubtime − datetime): mediana 9.1 min, p90 31.0 min
- Por região (estações da última escuta): America do Norte 994, Europa 780, Africa 381, Asia 250, America do Sul 143, Oriente Medio 84, Asia Norte/Siberia 69, Oceania 50, Asia Central 29, America Central/Caribe 4, Antartida 2
- Estações WIS2 distintas acumuladas: 6728
- Amostra BUFR SYNOP: baixados 12, decodificados 12; presença: temperatura 12, tmax_tmin 12, rajada 12, neve 12, precipitacao 12, tempo_presente 12
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 27/27 | 0.2 | não | {"estacoes": 812, "com_onda": 148, "com_rajada": 511, "ate_3h": 809, "idade_med_min": 54.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 27/27 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 27/27 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 27/27 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 27/27 | 0.4 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 27/27 | 2.1 | não | {} |
| Meteo-France La Reuniao | 26/27 | 0.9 | não | {} |
| BoM ciclones | 0/27 | 0.1 | não | HTTP 403 |
| Fiji Met | 27/27 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/27 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 27/27 | 0.8 | * | {"eventos": 959, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179754803 |
| USGS feed 1 h (latencia) | 27/27 | 0.0 | * | {"eventos": 13, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797547973000, "evento_mais_recente_min": 4.8} |
| PTWC Atom (tsunami.gov) | 27/27 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 27/27 | 0.1 | não | {"itens": 1, "titulos": ["45 miles NW of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 27/27 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 27/27 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 27/27 | 0.3 | * | {"alertas": 458, "tipos": 30, "de_interesse": {"Coastal Flood Advisory": 6, "High Wind Warning": 3, "High Wind Watch": 13, "Flood Advisory": 1, "Wind Advisory": |
| Meteoalarm Alemanha (CAP) | 19/27 | 21.5 | não | {"alertas": 215} |
| INMET Alert-AS (RSS) | 23/27 | 2.6 | não | {"itens": 85, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempesta |
| WMO SWIC (json) | 27/27 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 25/25 | 3.5 | não | {"arquivos": 4887, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

