# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-27T05:59:01Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 70 | sucesso: 70 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.4 min, p90 13.3 min
- Última execução: 4991 estações | com temperatura 4948 | com rajada 346 | com neve 133 | SPECI 160 | com precipitação 152
- Formato lido: csv | linhas no cache 4991 | observações únicas 4991
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.5 min, p90 44.2 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3017, Europa 818, Asia 411, America do Sul 200, Africa 195, Oriente Medio 160, Oceania 71, Asia Norte/Siberia 40, Asia Central 32, Antartida 25, America Central/Caribe 20, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5537
- Estações que emitiram SPECI no período: 1916

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 54/54; globalbroker.inmet.gov.br 51/54; gb.wis.cma.cn 53/54; wis2globalbroker.nws.noaa.gov 0/54
- Escutas bem-sucedidas: 54 de 54
- Última escuta (20.0 min via globalbroker.meteo.fr): 2743 mensagens únicas, 1946 estações distintas, 60 centros publicadores
- Subtópicos: synop 2419, ship 322, wind-profile-radar 2
- Latência (pubtime − datetime): mediana 5.3 min, p90 22.8 min
- Por região (estações da última escuta): America do Norte 1058, Europa 402, Africa 240, Oriente Medio 90, America do Sul 67, Asia 66, Asia Central 14, Asia Norte/Siberia 4, America Central/Caribe 3, Antartida 1, Oceania 1
- Estações WIS2 distintas acumuladas: 7192
- Amostra BUFR SYNOP: baixados 14, decodificados 14; presença: temperatura 14, tmax_tmin 13, rajada 14, neve 13, precipitacao 14, tempo_presente 13
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 65/65 | 0.2 | não | {"estacoes": 760, "com_onda": 122, "com_rajada": 498, "ate_3h": 760, "idade_med_min": 41.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 65/65 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 65/65 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 65/65 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 65/65 | 0.6 | * | {"sistemas": 2, "ultimo_registro": "2026-12-24 00:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 65/65 | 2.1 | não | {} |
| Meteo-France La Reuniao | 60/65 | 1.0 | não | {} |
| BoM ciclones | 0/65 | 0.1 | não | HTTP 403 |
| Fiji Met | 65/65 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/65 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 65/65 | 0.6 | * | {"eventos": 913, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 65/65 | 0.0 | * | {"eventos": 4, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798351100000, "evento_mais_recente_min": 12.6} |
| PTWC Atom (tsunami.gov) | 65/65 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 65/65 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 65/65 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 65/65 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 65/65 | 0.3 | * | {"alertas": 562, "tipos": 33, "de_interesse": {"Wind Advisory": 8, "High Wind Watch": 11, "Flood Warning": 73, "Coastal Flood Advisory": 12, "Flood Watch": 14,  |
| Meteoalarm Alemanha (CAP) | 57/65 | 10.8 | não | {"alertas": 173} |
| INMET Alert-AS (RSS) | 55/65 | 2.4 | não | {"itens": 99, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Tem |
| WMO SWIC (json) | 64/65 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 63/63 | 3.4 | não | {"arquivos": 4934, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261224", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1592166"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261224", "atraso_dias": 2, "tamanho_bytes": "11169059", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-26T05:59:59Z", "atraso_h": 5.2, "arquivos_listados": 360}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.11, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/360/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/359/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

