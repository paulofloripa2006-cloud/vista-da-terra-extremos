# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-30T17:46:43Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 82 | sucesso: 82 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.5 min, p90 13.2 min
- Última execução: 5287 estações | com temperatura 5238 | com rajada 310 | com neve 147 | SPECI 183 | com precipitação 578
- Formato lido: csv | linhas no cache 5287 | observações únicas 5287
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 25.1 min, p90 44.2 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3091, Europa 897, Asia 379, America do Sul 328, Africa 230, Oriente Medio 163, Oceania 70, Asia Norte/Siberia 39, Asia Central 32, America Central/Caribe 28, Antartida 28, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5501
- Estações que emitiram SPECI no período: 1950

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 64/64; globalbroker.inmet.gov.br 60/64; gb.wis.cma.cn 63/64; wis2globalbroker.nws.noaa.gov 0/64
- Escutas bem-sucedidas: 64 de 64
- Última escuta (20.0 min via globalbroker.meteo.fr): 3903 mensagens únicas, 2560 estações distintas, 72 centros publicadores
- Subtópicos: synop 3266, ship 579, temp 54, wind-profile-radar 3, wind-profile 1
- Latência (pubtime − datetime): mediana 5.5 min, p90 50.2 min
- Por região (estações da última escuta): America do Norte 1035, Europa 524, Africa 338, America do Sul 316, Asia 179, Oriente Medio 92, Oceania 50, Asia Central 16, Asia Norte/Siberia 6, America Central/Caribe 3, Antartida 1
- Estações WIS2 distintas acumuladas: 7258
- Amostra BUFR SYNOP: baixados 18, decodificados 18; presença: temperatura 18, tmax_tmin 17, rajada 18, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: HTTP 403; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 77/77 | 0.2 | não | {"estacoes": 794, "com_onda": 125, "com_rajada": 501, "ate_3h": 794, "idade_med_min": 46.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 77/77 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 77/77 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 77/77 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 77/77 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 77/77 | 2.1 | não | {} |
| Meteo-France La Reuniao | 72/77 | 1.0 | não | {} |
| BoM ciclones | 0/77 | 0.1 | não | HTTP 403 |
| Fiji Met | 77/77 | 5.6 | não | {} |
| Marinha do Brasil CHM | 0/77 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 77/77 | 0.7 | * | {"eventos": 908, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 77/77 | 0.0 | * | {"eventos": 4, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798652781000, "evento_mais_recente_min": 8.3} |
| PTWC Atom (tsunami.gov) | 77/77 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 77/77 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 77/77 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 77/77 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 77/77 | 0.3 | * | {"alertas": 733, "tipos": 33, "de_interesse": {"Flood Watch": 25, "Flood Advisory": 7, "Wind Advisory": 28, "Flood Warning": 80, "Coastal Flood Advisory": 9, "F |
| Meteoalarm Alemanha (CAP) | 69/77 | 10.1 | não | {"alertas": 152} |
| INMET Alert-AS (RSS) | 67/77 | 2.4 | não | {"itens": 102, "titulos": ["Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Tempest |
| WMO SWIC (json) | 76/77 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 75/75 | 3.4 | não | {"arquivos": 4895, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261228", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1595502"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261228", "atraso_dias": 2, "tamanho_bytes": "11197681", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-30T06:59:59Z", "atraso_h": 5.2, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.3, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/364/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/363/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

