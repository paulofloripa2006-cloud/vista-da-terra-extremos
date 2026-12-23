# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-23T23:15:25Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 55 | sucesso: 55 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.4 min
- Última execução: 5132 estações | com temperatura 5088 | com rajada 1451 | com neve 280 | SPECI 415 | com precipitação 529
- Formato lido: csv | linhas no cache 5132 | observações únicas 5132
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 41.0 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3192, Europa 823, America do Sul 335, Asia 278, Africa 165, Oriente Medio 141, Oceania 73, Asia Norte/Siberia 38, America Central/Caribe 30, Asia Central 29, Antartida 26, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5589
- Estações que emitiram SPECI no período: 1811

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 43/43; globalbroker.inmet.gov.br 42/43; gb.wis.cma.cn 43/43; wis2globalbroker.nws.noaa.gov 0/43
- Escutas bem-sucedidas: 43 de 43
- Última escuta (20.0 min via globalbroker.meteo.fr): 3428 mensagens únicas, 2479 estações distintas, 64 centros publicadores
- Subtópicos: synop 3062, ship 354, temp 10, wind-profile-radar 2
- Latência (pubtime − datetime): mediana 5.3 min, p90 50.2 min
- Por região (estações da última escuta): America do Norte 1030, Europa 513, America do Sul 430, Africa 333, Asia 65, Oceania 50, America Central/Caribe 46, Asia Norte/Siberia 5, Asia Central 5, Oriente Medio 1, Antartida 1
- Estações WIS2 distintas acumuladas: 7101
- Amostra BUFR SYNOP: baixados 14, decodificados 14; presença: temperatura 14, tmax_tmin 14, rajada 14, neve 14, precipitacao 14, tempo_presente 14
  - Falhas: HTTP 403; URLError: <urlopen error [Errno -5] No address associated with hostname>; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 52/52 | 0.2 | não | {"estacoes": 804, "com_onda": 131, "com_rajada": 507, "ate_3h": 804, "idade_med_min": 43.0, "por_regiao": {"Africa": 1, "Asia": 19, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 52/52 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 52/52 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 52/52 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 52/52 | 0.6 | * | {"sistemas": 3, "ultimo_registro": "2026-12-20 00:00:00", "amostra": [["BERTRAND", "SI"], ["YANI", "SP"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 52/52 | 2.1 | não | {} |
| Meteo-France La Reuniao | 48/52 | 1.0 | não | {} |
| BoM ciclones | 0/52 | 0.1 | não | HTTP 403 |
| Fiji Met | 52/52 | 5.5 | não | {} |
| Marinha do Brasil CHM | 0/52 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 52/52 | 0.6 | * | {"eventos": 951, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 52/52 | 0.0 | * | {"eventos": 10, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798067599000, "evento_mais_recente_min": 10.4} |
| PTWC Atom (tsunami.gov) | 52/52 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 52/52 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 52/52 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 52/52 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 52/52 | 0.3 | * | {"alertas": 995, "tipos": 43, "de_interesse": {"Flood Watch": 23, "Wind Advisory": 50, "High Wind Warning": 19, "Flood Warning": 47, "Flood Advisory": 12, "Lake |
| Meteoalarm Alemanha (CAP) | 44/52 | 12.5 | não | {"alertas": 179} |
| INMET Alert-AS (RSS) | 42/52 | 2.4 | não | {"itens": 96, "titulos": ["Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Onda de Calor. Severidade Grau: Grande Perigo", "Aviso de Tempesta |
| WMO SWIC (json) | 51/52 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 50/50 | 3.4 | não | {"arquivos": 4900, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

