# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-21T09:10:12Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 45 | sucesso: 45 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.2 min, p90 13.5 min
- Última execução: 4968 estações | com temperatura 4927 | com rajada 344 | com neve 200 | SPECI 193 | com precipitação 205
- Formato lido: csv | linhas no cache 4968 | observações únicas 4968
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 41.0 min (medianas das execuções)
- Estações distintas vistas no período: 5623
- Por região (última execução): America do Norte 3073, Europa 783, Asia 383, America do Sul 228, Africa 172, Oriente Medio 140, Oceania 74, Asia Norte/Siberia 41, Asia Central 31, America Central/Caribe 22, Antartida 19, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5564
- Estações que emitiram SPECI no período: 1651

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 35/35; globalbroker.inmet.gov.br 35/35; gb.wis.cma.cn 35/35; wis2globalbroker.nws.noaa.gov 0/35
- Escutas bem-sucedidas: 35 de 35
- Última escuta (20.0 min via globalbroker.meteo.fr): 1945 mensagens únicas, 1155 estações distintas, 27 centros publicadores
- Subtópicos: synop 1555, ship 389, wind-profile-radar 1
- Latência (pubtime − datetime): mediana 11.2 min, p90 50.2 min
- Por região (estações da última escuta): America do Norte 522, America do Sul 373, Europa 161, Africa 46, America Central/Caribe 42, Asia 5, Asia Central 5, Asia Norte/Siberia 1
- Estações WIS2 distintas acumuladas: 6958
- Amostra BUFR SYNOP: baixados 14, decodificados 14; presença: temperatura 14, tmax_tmin 14, rajada 14, neve 14, precipitacao 14, tempo_presente 14
  - Falhas: HTTP 403; HTTP 403; HTTP 403; HTTP 403; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 43/43 | 0.2 | não | {"estacoes": 804, "com_onda": 132, "com_rajada": 513, "ate_3h": 804, "idade_med_min": 40.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 43/43 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 43/43 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 43/43 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 43/43 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 43/43 | 2.1 | não | {} |
| Meteo-France La Reuniao | 40/43 | 1.0 | não | {} |
| BoM ciclones | 0/43 | 0.1 | não | HTTP 403 |
| Fiji Met | 43/43 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/43 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 43/43 | 0.8 | * | {"eventos": 911, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 43/43 | 0.0 | * | {"eventos": 9, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797844193000, "evento_mais_recente_min": 2.6} |
| PTWC Atom (tsunami.gov) | 43/43 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 43/43 | 0.1 | não | {"itens": 1, "titulos": ["near the Kuril Islands, Russia"]} |
| Coletor proprio vulcoes.json | 43/43 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 43/43 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 43/43 | 0.3 | * | {"alertas": 751, "tipos": 35, "de_interesse": {"Coastal Flood Advisory": 12, "Coastal Flood Watch": 4, "Wind Advisory": 52, "Freeze Watch": 35, "High Wind Warni |
| Meteoalarm Alemanha (CAP) | 35/43 | 13.0 | não | {"alertas": 97} |
| INMET Alert-AS (RSS) | 36/43 | 2.5 | não | {"itens": 76, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Chuvas I |
| WMO SWIC (json) | 42/43 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 41/41 | 3.4 | não | {"arquivos": 4981, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261218", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1590734"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261218", "atraso_dias": 2, "tamanho_bytes": "11052573", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-20T04:59:59Z", "atraso_h": 5.4, "arquivos_listados": 348}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.14, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/354/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/353/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

