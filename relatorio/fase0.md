# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-29T04:42:42Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 77 | sucesso: 77 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.6 min, p90 13.2 min
- Última execução: 5013 estações | com temperatura 4972 | com rajada 420 | com neve 126 | SPECI 97 | com precipitação 346
- Formato lido: csv | linhas no cache 5013 | observações únicas 5013
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 24.2 min, p90 44.8 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3079, Europa 799, Asia 404, America do Sul 221, Africa 156, Oriente Medio 152, Oceania 75, Asia Norte/Siberia 43, Asia Central 32, Antartida 28, America Central/Caribe 22, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5485
- Estações que emitiram SPECI no período: 1924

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
| NDBC latest_obs | 72/72 | 0.2 | não | {"estacoes": 761, "com_onda": 128, "com_rajada": 504, "ate_3h": 761, "idade_med_min": 48.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 72/72 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 72/72 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 72/72 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 72/72 | 0.5 | * | {"sistemas": 2, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 72/72 | 2.1 | não | {} |
| Meteo-France La Reuniao | 67/72 | 1.0 | não | {} |
| BoM ciclones | 0/72 | 0.1 | não | HTTP 403 |
| Fiji Met | 72/72 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/72 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 72/72 | 0.7 | * | {"eventos": 894, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 72/72 | 0.0 | * | {"eventos": 10, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798519320000, "evento_mais_recente_min": 22.4} |
| PTWC Atom (tsunami.gov) | 72/72 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 72/72 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 72/72 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 72/72 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 72/72 | 0.3 | * | {"alertas": 697, "tipos": 35, "de_interesse": {"Flood Warning": 100, "High Wind Warning": 10, "Wind Advisory": 14, "Flood Watch": 26, "Coastal Flood Advisory":  |
| Meteoalarm Alemanha (CAP) | 64/72 | 10.5 | não | {"alertas": 140} |
| INMET Alert-AS (RSS) | 62/72 | 2.4 | não | {"itens": 93, "titulos": ["Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Baixa |
| WMO SWIC (json) | 71/72 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 70/70 | 3.4 | não | {"arquivos": 4918, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

