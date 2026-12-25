# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-25T06:24:43Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 60 | sucesso: 60 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.3 min
- Última execução: 5113 estações | com temperatura 5070 | com rajada 827 | com neve 281 | SPECI 202 | com precipitação 777
- Formato lido: csv | linhas no cache 5113 | observações únicas 5113
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.5 min, p90 41.1 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3165, Europa 793, Asia 363, America do Sul 268, Africa 175, Oriente Medio 143, Oceania 76, Asia Norte/Siberia 40, America Central/Caribe 32, Asia Central 29, Antartida 27, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5584
- Estações que emitiram SPECI no período: 1874

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 47/47; globalbroker.inmet.gov.br 46/47; gb.wis.cma.cn 47/47; wis2globalbroker.nws.noaa.gov 0/47
- Escutas bem-sucedidas: 47 de 47
- Última escuta (20.0 min via globalbroker.meteo.fr): 3120 mensagens únicas, 1907 estações distintas, 52 centros publicadores
- Subtópicos: synop 2307, ship 727, temp 67, wind-profile-radar 19
- Latência (pubtime − datetime): mediana 15.9 min, p90 40.1 min
- Por região (estações da última escuta): America do Sul 628, Europa 442, America do Norte 413, Asia 207, Oriente Medio 89, Africa 88, Asia Central 16, Asia Norte/Siberia 12, Oceania 4, Antartida 3, America Central/Caribe 3, ? 2
- Estações WIS2 distintas acumuladas: 7160
- Amostra BUFR SYNOP: baixados 13, decodificados 13; presença: temperatura 13, tmax_tmin 13, rajada 13, neve 13, precipitacao 13, tempo_presente 13
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 57/57 | 0.2 | não | {"estacoes": 803, "com_onda": 193, "com_rajada": 504, "ate_3h": 802, "idade_med_min": 54.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 57/57 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 57/57 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 57/57 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 57/57 | 0.6 | * | {"sistemas": 3, "ultimo_registro": "2026-12-20 12:00:00", "amostra": [["BERTRAND", "SI"], ["YANI", "SP"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 57/57 | 2.1 | não | {} |
| Meteo-France La Reuniao | 53/57 | 1.0 | não | {} |
| BoM ciclones | 0/57 | 0.1 | não | HTTP 403 |
| Fiji Met | 57/57 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/57 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 57/57 | 0.6 | * | {"eventos": 914, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 57/57 | 0.0 | * | {"eventos": 8, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798179859000, "evento_mais_recente_min": 12.5} |
| PTWC Atom (tsunami.gov) | 57/57 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 57/57 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 57/57 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 57/57 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 57/57 | 0.3 | * | {"alertas": 757, "tipos": 40, "de_interesse": {"Coastal Flood Advisory": 27, "Flood Warning": 136, "Lake Wind Advisory": 2, "Flash Flood Warning": 8, "Flood Adv |
| Meteoalarm Alemanha (CAP) | 49/57 | 11.7 | não | {"alertas": 166} |
| INMET Alert-AS (RSS) | 47/57 | 2.4 | não | {"itens": 97, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Baixa Umidade. Sev |
| WMO SWIC (json) | 56/57 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 55/55 | 3.4 | não | {"arquivos": 4938, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261222", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1587989"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261222", "atraso_dias": 2, "tamanho_bytes": "11169921", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-24T06:59:59Z", "atraso_h": 4.9, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.24, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/358/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/357/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

