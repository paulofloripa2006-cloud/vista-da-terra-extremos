# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-24T03:27:11Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 56 | sucesso: 56 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.4 min
- Última execução: 5033 estações | com temperatura 4984 | com rajada 1103 | com neve 260 | SPECI 374 | com precipitação 750
- Formato lido: csv | linhas no cache 5033 | observações únicas 5033
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.8 min, p90 41.1 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3140, Europa 785, Asia 360, America do Sul 245, Africa 165, Oriente Medio 140, Oceania 76, Asia Norte/Siberia 40, Asia Central 29, Antartida 26, America Central/Caribe 25, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5588
- Estações que emitiram SPECI no período: 1828

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 44/44; globalbroker.inmet.gov.br 43/44; gb.wis.cma.cn 44/44; wis2globalbroker.nws.noaa.gov 0/44
- Escutas bem-sucedidas: 44 de 44
- Última escuta (20.0 min via globalbroker.meteo.fr): 2323 mensagens únicas, 1326 estações distintas, 42 centros publicadores
- Subtópicos: synop 1727, ship 537, temp 55, wind-profile-radar 4
- Latência (pubtime − datetime): mediana 16.8 min, p90 31.5 min
- Por região (estações da última escuta): America do Sul 628, America do Norte 397, Europa 165, Asia 66, Africa 25, Asia Central 15, Asia Norte/Siberia 10, America Central/Caribe 10, Oceania 4, Oriente Medio 3, Antartida 3
- Estações WIS2 distintas acumuladas: 7118
- Amostra BUFR SYNOP: baixados 12, decodificados 12; presença: temperatura 12, tmax_tmin 12, rajada 12, neve 12, precipitacao 12, tempo_presente 12
  - Falhas: HTTP 403; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 53/53 | 0.2 | não | {"estacoes": 768, "com_onda": 183, "com_rajada": 503, "ate_3h": 768, "idade_med_min": 39.0, "por_regiao": {"Asia": 21, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 53/53 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 53/53 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 53/53 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 53/53 | 0.6 | * | {"sistemas": 3, "ultimo_registro": "2026-12-20 00:00:00", "amostra": [["BERTRAND", "SI"], ["YANI", "SP"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 53/53 | 2.1 | não | {} |
| Meteo-France La Reuniao | 49/53 | 1.0 | não | {} |
| BoM ciclones | 0/53 | 0.1 | não | HTTP 403 |
| Fiji Met | 53/53 | 5.6 | não | {} |
| Marinha do Brasil CHM | 0/53 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 53/53 | 0.6 | * | {"eventos": 919, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 53/53 | 0.0 | * | {"eventos": 3, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798082779000, "evento_mais_recente_min": 15.0} |
| PTWC Atom (tsunami.gov) | 53/53 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 53/53 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 53/53 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 53/53 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 53/53 | 0.3 | * | {"alertas": 886, "tipos": 40, "de_interesse": {"Flood Watch": 25, "High Wind Warning": 22, "Wind Advisory": 44, "Flash Flood Warning": 16, "Flood Warning": 59,  |
| Meteoalarm Alemanha (CAP) | 45/53 | 12.4 | não | {"alertas": 158} |
| INMET Alert-AS (RSS) | 43/53 | 2.4 | não | {"itens": 89, "titulos": ["Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Tempesta |
| WMO SWIC (json) | 52/53 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 51/51 | 3.4 | não | {"arquivos": 4910, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261221", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1588763"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261221", "atraso_dias": 2, "tamanho_bytes": "11144183", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": null, "erro": "URLError: <urlopen error [SSL: UNEXPECTED_EOF_WHILE_READING] EOF occurred in violation of protocol (_ssl.c:1011)>"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-23T06:59:59Z", "atraso_h": 4.8, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.21, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/357/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/356/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

