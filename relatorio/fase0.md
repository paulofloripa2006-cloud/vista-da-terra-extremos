# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-28T22:41:37Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 76 | sucesso: 76 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.0 min, p90 13.3 min
- Última execução: 5181 estações | com temperatura 5133 | com rajada 794 | com neve 160 | SPECI 171 | com precipitação 288
- Formato lido: csv | linhas no cache 5181 | observações únicas 5181
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 24.2 min, p90 44.2 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3176, Europa 824, America do Sul 346, Asia 286, Africa 205, Oriente Medio 140, Oceania 73, Asia Norte/Siberia 39, America Central/Caribe 31, Antartida 30, Asia Central 29, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5484
- Estações que emitiram SPECI no período: 1925

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 59/59; globalbroker.inmet.gov.br 55/59; gb.wis.cma.cn 58/59; wis2globalbroker.nws.noaa.gov 0/59
- Escutas bem-sucedidas: 59 de 59
- Última escuta (20.0 min via globalbroker.meteo.fr): 2721 mensagens únicas, 1636 estações distintas, 58 centros publicadores
- Subtópicos: synop 2092, ship 611, wind-profile-radar 18
- Latência (pubtime − datetime): mediana 10.8 min, p90 25.6 min
- Por região (estações da última escuta): America do Norte 506, Europa 451, Africa 192, Asia 181, America do Sul 146, Oriente Medio 85, Oceania 52, Asia Central 18, America Central/Caribe 3, Antartida 2
- Estações WIS2 distintas acumuladas: 7212
- Amostra BUFR SYNOP: baixados 20, decodificados 20; presença: temperatura 20, tmax_tmin 20, rajada 20, neve 20, precipitacao 20, tempo_presente 20
  - Falhas: URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 71/71 | 0.2 | não | {"estacoes": 806, "com_onda": 131, "com_rajada": 504, "ate_3h": 805, "idade_med_min": 41.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 71/71 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 71/71 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 71/71 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 71/71 | 0.5 | * | {"sistemas": 2, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 71/71 | 2.1 | não | {} |
| Meteo-France La Reuniao | 66/71 | 1.0 | não | {} |
| BoM ciclones | 0/71 | 0.1 | não | HTTP 403 |
| Fiji Met | 71/71 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/71 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 71/71 | 0.7 | * | {"eventos": 932, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 71/71 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798497660000, "evento_mais_recente_min": 11.8} |
| PTWC Atom (tsunami.gov) | 71/71 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 71/71 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 71/71 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 71/71 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 71/71 | 0.3 | * | {"alertas": 734, "tipos": 35, "de_interesse": {"Wind Advisory": 34, "Coastal Flood Warning": 7, "Coastal Flood Advisory": 17, "Flood Warning": 109, "Flood Advis |
| Meteoalarm Alemanha (CAP) | 63/71 | 10.8 | não | {"alertas": 193} |
| INMET Alert-AS (RSS) | 61/71 | 2.4 | não | {"itens": 107, "titulos": ["Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Baix |
| WMO SWIC (json) | 70/71 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 69/69 | 3.4 | não | {"arquivos": 4928, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261226", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1589936"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261226", "atraso_dias": 2, "tamanho_bytes": "11202761", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": false}, "final": {"ok": false}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": null, "bytes": 0, "segundos": 60.07, "erro": "URLError: <urlopen error [Errno 101] Network is unreachable>"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/362/ → None URLError: <urlopen error [Errno 101] Network is unreachable>
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/361/ → None URLError: <urlopen error [Errno 101] Network is unreachable>
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → None URLError: <urlopen error [Errno 101] Network is unreachable>

