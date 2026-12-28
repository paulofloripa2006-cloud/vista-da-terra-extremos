# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-28T11:51:53Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 75 | sucesso: 75 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.3 min, p90 13.3 min
- Última execução: 5060 estações | com temperatura 5012 | com rajada 442 | com neve 152 | SPECI 286 | com precipitação 259
- Formato lido: csv | linhas no cache 5060 | observações únicas 5060
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 24.6 min, p90 44.8 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3002, Europa 896, Asia 400, America do Sul 219, Africa 197, Oriente Medio 155, Oceania 73, Asia Norte/Siberia 41, Asia Central 32, Antartida 25, America Central/Caribe 18, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5487
- Estações que emitiram SPECI no período: 1919

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 58/58; globalbroker.inmet.gov.br 54/58; gb.wis.cma.cn 57/58; wis2globalbroker.nws.noaa.gov 0/58
- Escutas bem-sucedidas: 58 de 58
- Última escuta (20.0 min via globalbroker.meteo.fr): 2288 mensagens únicas, 1408 estações distintas, 75 centros publicadores
- Subtópicos: synop 1775, ship 495, wind-profile-radar 18
- Latência (pubtime − datetime): mediana 10.2 min, p90 61.4 min
- Por região (estações da última escuta): Europa 424, Africa 392, America do Norte 162, America do Sul 154, Asia 113, Oriente Medio 90, Oceania 49, Asia Central 16, America Central/Caribe 4, Antartida 2, Asia Norte/Siberia 2
- Estações WIS2 distintas acumuladas: 7209
- Amostra BUFR SYNOP: baixados 18, decodificados 18; presença: temperatura 18, tmax_tmin 18, rajada 18, neve 18, precipitacao 18, tempo_presente 18
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 70/70 | 0.2 | não | {"estacoes": 799, "com_onda": 169, "com_rajada": 503, "ate_3h": 798, "idade_med_min": 51.0, "por_regiao": {"Asia": 18, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 70/70 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 70/70 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 70/70 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 70/70 | 0.5 | * | {"sistemas": 2, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 70/70 | 2.1 | não | {} |
| Meteo-France La Reuniao | 65/70 | 1.0 | não | {} |
| BoM ciclones | 0/70 | 0.1 | não | HTTP 403 |
| Fiji Met | 70/70 | 5.8 | não | {} |
| Marinha do Brasil CHM | 0/70 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 70/70 | 0.7 | * | {"eventos": 920, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 70/70 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798458660000, "evento_mais_recente_min": 13.7} |
| PTWC Atom (tsunami.gov) | 70/70 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 70/70 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 70/70 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 70/70 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 70/70 | 0.3 | * | {"alertas": 733, "tipos": 34, "de_interesse": {"Wind Advisory": 44, "High Wind Watch": 11, "High Wind Warning": 12, "Coastal Flood Advisory": 18, "Coastal Flood |
| Meteoalarm Alemanha (CAP) | 62/70 | 10.5 | não | {"alertas": 187} |
| INMET Alert-AS (RSS) | 60/70 | 2.4 | não | {"itens": 98, "titulos": ["Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso d |
| WMO SWIC (json) | 69/70 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 68/68 | 3.4 | não | {"arquivos": 4996, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261225", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1594790"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261225", "atraso_dias": 2, "tamanho_bytes": "11177927", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-27T06:59:59Z", "atraso_h": 4.4, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.04, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/361/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/360/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

