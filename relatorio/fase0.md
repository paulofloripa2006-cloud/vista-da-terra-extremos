# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-22T01:36:16Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 47 | sucesso: 47 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.7 min, p90 13.4 min
- Última execução: 5237 estações | com temperatura 5189 | com rajada 973 | com neve 208 | SPECI 151 | com precipitação 212
- Formato lido: csv | linhas no cache 5237 | observações únicas 5237
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 40.4 min (medianas das execuções)
- Estações distintas vistas no período: 5623
- Por região (última execução): America do Norte 3209, Europa 847, America do Sul 355, Asia 279, Africa 201, Oriente Medio 146, Oceania 73, Asia Norte/Siberia 37, America Central/Caribe 30, Antartida 29, Asia Central 29, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5568
- Estações que emitiram SPECI no período: 1675

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 37/37; globalbroker.inmet.gov.br 36/37; gb.wis.cma.cn 37/37; wis2globalbroker.nws.noaa.gov 0/37
- Escutas bem-sucedidas: 37 de 37
- Última escuta (20.0 min via globalbroker.meteo.fr): 1787 mensagens únicas, 1092 estações distintas, 25 centros publicadores
- Subtópicos: synop 1342, ship 444, wind-profile-radar 1
- Latência (pubtime − datetime): mediana 10.5 min, p90 40.2 min
- Por região (estações da última escuta): America do Norte 635, Europa 163, America do Sul 97, Asia 58, Asia Norte/Siberia 54, Asia Central 45, Oriente Medio 17, Africa 15, America Central/Caribe 8
- Estações WIS2 distintas acumuladas: 6969
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: HTTP 403; HTTP 403; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 45/45 | 0.2 | não | {"estacoes": 780, "com_onda": 129, "com_rajada": 510, "ate_3h": 779, "idade_med_min": 48.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 45/45 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 45/45 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 45/45 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 45/45 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 45/45 | 2.1 | não | {} |
| Meteo-France La Reuniao | 42/45 | 1.0 | não | {} |
| BoM ciclones | 0/45 | 0.1 | não | HTTP 403 |
| Fiji Met | 45/45 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/45 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 45/45 | 0.8 | * | {"eventos": 898, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 45/45 | 0.0 | * | {"eventos": 8, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797903318000, "evento_mais_recente_min": 3.5} |
| PTWC Atom (tsunami.gov) | 45/45 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 45/45 | 0.1 | não | {"itens": 1, "titulos": ["35 miles W of Atka Village, Alaska"]} |
| Coletor proprio vulcoes.json | 45/45 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 45/45 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 45/45 | 0.3 | * | {"alertas": 886, "tipos": 36, "de_interesse": {"Flood Warning": 14, "Cold Weather Advisory": 22, "Wind Advisory": 46, "High Wind Warning": 21, "Extreme Cold War |
| Meteoalarm Alemanha (CAP) | 37/45 | 12.8 | não | {"alertas": 98} |
| INMET Alert-AS (RSS) | 37/45 | 2.5 | não | {"itens": 80, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Tem |
| WMO SWIC (json) | 44/45 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 43/43 | 3.4 | não | {"arquivos": 4947, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261219", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1588939"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261219", "atraso_dias": 2, "tamanho_bytes": "11064040", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-21T06:59:59Z", "atraso_h": 5.2, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.11, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/355/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/354/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

