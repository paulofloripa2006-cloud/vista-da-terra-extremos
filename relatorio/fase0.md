# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-25T14:53:07Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 62 | sucesso: 62 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.3 min
- Última execução: 5223 estações | com temperatura 5181 | com rajada 799 | com neve 233 | SPECI 167 | com precipitação 301
- Formato lido: csv | linhas no cache 5223 | observações únicas 5223
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.4 min, p90 41.1 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3159, Europa 851, Asia 324, America do Sul 315, Africa 222, Oriente Medio 159, Oceania 67, Asia Norte/Siberia 40, Asia Central 32, America Central/Caribe 27, Antartida 25, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5584
- Estações que emitiram SPECI no período: 1882

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 48/48; globalbroker.inmet.gov.br 47/48; gb.wis.cma.cn 48/48; wis2globalbroker.nws.noaa.gov 0/48
- Escutas bem-sucedidas: 48 de 48
- Última escuta (20.0 min via globalbroker.meteo.fr): 4657 mensagens únicas, 3170 estações distintas, 85 centros publicadores
- Subtópicos: synop 3926, ship 710, wind-profile-radar 20, temp 1
- Latência (pubtime − datetime): mediana 10.2 min, p90 27.1 min
- Por região (estações da última escuta): America do Norte 973, Europa 680, Africa 420, Asia 302, America do Sul 278, Oriente Medio 183, Asia Central 148, Asia Norte/Siberia 123, Oceania 55, America Central/Caribe 5, Antartida 3
- Estações WIS2 distintas acumuladas: 7167
- Amostra BUFR SYNOP: baixados 15, decodificados 15; presença: temperatura 15, tmax_tmin 15, rajada 15, neve 15, precipitacao 15, tempo_presente 15
  - Falhas: HTTP 403; HTTP 401; URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 58/58 | 0.2 | não | {"estacoes": 802, "com_onda": 131, "com_rajada": 500, "ate_3h": 801, "idade_med_min": 53.0, "por_regiao": {"Asia": 23, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 58/58 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 58/58 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 58/58 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 58/58 | 0.6 | * | {"sistemas": 3, "ultimo_registro": "2026-12-20 12:00:00", "amostra": [["BERTRAND", "SI"], ["YANI", "SP"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 58/58 | 2.1 | não | {} |
| Meteo-France La Reuniao | 54/58 | 1.0 | não | {} |
| BoM ciclones | 0/58 | 0.1 | não | HTTP 403 |
| Fiji Met | 58/58 | 5.7 | não | {} |
| Marinha do Brasil CHM | 0/58 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 58/58 | 0.6 | * | {"eventos": 920, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 58/58 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798210339000, "evento_mais_recente_min": 3.9} |
| PTWC Atom (tsunami.gov) | 58/58 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 58/58 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 58/58 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 58/58 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 58/58 | 0.3 | * | {"alertas": 709, "tipos": 39, "de_interesse": {"Flood Warning": 146, "Flood Watch": 4, "High Wind Watch": 5, "Wind Advisory": 12, "Flood Advisory": 7, "Coastal  |
| Meteoalarm Alemanha (CAP) | 50/58 | 11.3 | não | {"alertas": 167} |
| INMET Alert-AS (RSS) | 48/58 | 2.4 | não | {"itens": 106, "titulos": ["Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Te |
| WMO SWIC (json) | 57/58 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 56/56 | 3.4 | não | {"arquivos": 4978, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261223", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1583402"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261223", "atraso_dias": 2, "tamanho_bytes": "11164468", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": null, "erro": "TimeoutError: The read operation timed out"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-25T06:59:59Z", "atraso_h": 4.7, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.15, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/359/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/358/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

