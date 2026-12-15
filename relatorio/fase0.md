# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-15T12:05:22Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 20 | sucesso: 20 (100.0%)
- Atraso do agendamento do GitHub: mediana 11.2 min, p90 13.5 min
- Última execução: 4977 estações | com temperatura 4928 | com rajada 472 | com neve 254 | SPECI 143 | com precipitação 452
- Formato lido: csv | linhas no cache 4977 | observações únicas 4977
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 14.4 min, p90 19.4 min (medianas das execuções)
- Estações distintas vistas no período: 5533
- Por região (última execução): America do Norte 3015, Europa 864, Asia 399, Africa 216, America do Sul 165, Oriente Medio 141, Oceania 66, Asia Norte/Siberia 41, Asia Central 32, Antartida 20, America Central/Caribe 16, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 1434, 40-70: 3000, 70-130: 7, <20min: 30, >130: 774
- Estações que emitiram SPECI no período: 1049

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 15/15; globalbroker.inmet.gov.br 15/15; gb.wis.cma.cn 15/15; wis2globalbroker.nws.noaa.gov 0/15
- Escutas bem-sucedidas: 15 de 15
- Última escuta (20.0 min via globalbroker.meteo.fr): 4008 mensagens únicas, 2228 estações distintas, 54 centros publicadores
- Subtópicos: synop 3373, ship 629, temp 5, wind-profile 1
- Latência (pubtime − datetime): mediana 5.3 min, p90 50.1 min
- Por região (estações da última escuta): America do Norte 1058, America do Sul 446, Europa 352, Africa 166, Asia 78, America Central/Caribe 45, Asia Central 35, Asia Norte/Siberia 30, Oriente Medio 16, Antartida 2
- Estações WIS2 distintas acumuladas: 6494
- Amostra BUFR SYNOP: baixados 18, decodificados 18; presença: temperatura 18, tmax_tmin 18, rajada 18, neve 18, precipitacao 18, tempo_presente 18
  - Falhas: HTTP 403; HTTP 403; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 20/20 | 0.2 | não | {"estacoes": 803, "com_onda": 126, "com_rajada": 512, "ate_3h": 798, "idade_med_min": 47.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 20/20 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 20/20 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 20/20 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 20/20 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 20/20 | 2.1 | não | {} |
| Meteo-France La Reuniao | 20/20 | 0.9 | não | {} |
| BoM ciclones | 0/20 | 0.1 | não | HTTP 403 |
| Fiji Met | 20/20 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/20 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 20/20 | 0.7 | * | {"eventos": 936, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179733630 |
| USGS feed 1 h (latencia) | 20/20 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797336292000, "evento_mais_recente_min": 9.9} |
| PTWC Atom (tsunami.gov) | 20/20 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 20/20 | 0.1 | não | {"itens": 1, "titulos": ["90 miles SE of Buldir I., Alaska"]} |
| Coletor proprio vulcoes.json | 20/20 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 20/20 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 20/20 | 0.3 | * | {"alertas": 576, "tipos": 29, "de_interesse": {"High Wind Warning": 10, "Wind Advisory": 9, "Flood Warning": 33, "Lake Wind Advisory": 3, "Flood Watch": 7, "Fre |
| Meteoalarm Alemanha (CAP) | 12/20 | 29.1 | não | {"alertas": 305} |
| INMET Alert-AS (RSS) | 18/20 | 2.3 | não | {"itens": 81, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Baixa Um |
| WMO SWIC (json) | 20/20 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 18/18 | 3.4 | não | {"arquivos": 4878, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261213", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1591251"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261213", "atraso_dias": 1, "tamanho_bytes": "10989267", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-14T16:59:59Z", "atraso_h": 4.5, "arquivos_listados": 492}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.04, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/348/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/347/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

