# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-28T02:55:42Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 74 | sucesso: 74 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.4 min, p90 13.3 min
- Última execução: 4982 estações | com temperatura 4931 | com rajada 264 | com neve 159 | SPECI 53 | com precipitação 258
- Formato lido: csv | linhas no cache 4982 | observações únicas 4982
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 24.2 min, p90 44.2 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3084, Europa 792, Asia 386, America do Sul 225, Africa 156, Oriente Medio 144, Oceania 74, Asia Norte/Siberia 41, Asia Central 30, Antartida 25, America Central/Caribe 23, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5489
- Estações que emitiram SPECI no período: 1915

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 57/57; globalbroker.inmet.gov.br 53/57; gb.wis.cma.cn 56/57; wis2globalbroker.nws.noaa.gov 0/57
- Escutas bem-sucedidas: 57 de 57
- Última escuta (20.0 min via globalbroker.meteo.fr): 2498 mensagens únicas, 1824 estações distintas, 57 centros publicadores
- Subtópicos: synop 2116, ship 259, temp 120, wind-profile-radar 2, wind-profile 1
- Latência (pubtime − datetime): mediana 5.3 min, p90 63.2 min
- Por região (estações da última escuta): America do Norte 1001, Europa 249, Africa 181, America do Sul 124, Asia 120, Asia Norte/Siberia 89, America Central/Caribe 43, Oriente Medio 9, ? 3, Antartida 2, Oceania 2, Asia Central 1
- Estações WIS2 distintas acumuladas: 7205
- Amostra BUFR SYNOP: baixados 21, decodificados 21; presença: temperatura 21, tmax_tmin 21, rajada 21, neve 21, precipitacao 21, tempo_presente 21
  - Falhas: HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 69/69 | 0.2 | não | {"estacoes": 778, "com_onda": 176, "com_rajada": 509, "ate_3h": 777, "idade_med_min": 37.0, "por_regiao": {"Asia": 21, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 69/69 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 69/69 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 69/69 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 69/69 | 0.5 | * | {"sistemas": 2, "ultimo_registro": "2026-12-24 00:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 69/69 | 2.1 | não | {} |
| Meteo-France La Reuniao | 64/69 | 0.9 | não | {} |
| BoM ciclones | 0/69 | 0.1 | não | HTTP 403 |
| Fiji Met | 69/69 | 5.9 | não | {} |
| Marinha do Brasil CHM | 0/69 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 69/69 | 0.6 | * | {"eventos": 911, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 69/69 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798426487000, "evento_mais_recente_min": 5.9} |
| PTWC Atom (tsunami.gov) | 69/69 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 69/69 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 69/69 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 69/69 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 69/69 | 0.3 | * | {"alertas": 676, "tipos": 34, "de_interesse": {"Wind Advisory": 38, "High Wind Watch": 9, "High Wind Warning": 10, "Flood Warning": 68, "Flood Watch": 24, "Bliz |
| Meteoalarm Alemanha (CAP) | 61/69 | 10.2 | não | {"alertas": 184} |
| INMET Alert-AS (RSS) | 59/69 | 2.4 | não | {"itens": 97, "titulos": ["Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tem |
| WMO SWIC (json) | 68/69 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 67/67 | 3.4 | não | {"arquivos": 4975, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

