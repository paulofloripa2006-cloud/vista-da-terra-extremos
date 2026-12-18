# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-18T09:50:31Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 30 | sucesso: 30 (100.0%)
- Atraso do agendamento do GitHub: mediana 9.7 min, p90 13.4 min
- Última execução: 5139 estações | com temperatura 5094 | com rajada 259 | com neve 173 | SPECI 241 | com precipitação 162
- Formato lido: csv | linhas no cache 5139 | observações únicas 5139
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 23.8 min, p90 34.9 min (medianas das execuções)
- Estações distintas vistas no período: 5611
- Por região (última execução): America do Norte 3022, Europa 902, Asia 409, Africa 251, America do Sul 206, Oriente Medio 161, Oceania 69, Asia Norte/Siberia 41, Asia Central 32, Antartida 28, America Central/Caribe 16, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 1, 40-70: 19, >130: 5503
- Estações que emitiram SPECI no período: 1469

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 23/23; globalbroker.inmet.gov.br 23/23; gb.wis.cma.cn 23/23; wis2globalbroker.nws.noaa.gov 0/23
- Escutas bem-sucedidas: 23 de 23
- Última escuta (20.0 min via globalbroker.meteo.fr): 1347 mensagens únicas, 788 estações distintas, 28 centros publicadores
- Subtópicos: synop 929, ship 414, wind-profile-radar 3, temp 1
- Latência (pubtime − datetime): mediana 10.5 min, p90 46.5 min
- Por região (estações da última escuta): America do Norte 433, Europa 166, America do Sul 75, Asia Central 42, Asia Norte/Siberia 26, Africa 19, Oriente Medio 17, America Central/Caribe 7, Asia 3
- Estações WIS2 distintas acumuladas: 6737
- Amostra BUFR SYNOP: baixados 21, decodificados 21; presença: temperatura 21, tmax_tmin 21, rajada 21, neve 21, precipitacao 21, tempo_presente 21
  - Falhas: HTTP 403; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 29/29 | 0.2 | não | {"estacoes": 817, "com_onda": 159, "com_rajada": 505, "ate_3h": 814, "idade_med_min": 50.0, "por_regiao": {"Asia": 22, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 29/29 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 29/29 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 29/29 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 29/29 | 0.4 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 29/29 | 2.1 | não | {} |
| Meteo-France La Reuniao | 28/29 | 0.9 | não | {} |
| BoM ciclones | 0/29 | 0.1 | não | HTTP 403 |
| Fiji Met | 29/29 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/29 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 29/29 | 0.8 | * | {"eventos": 928, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179758741 |
| USGS feed 1 h (latencia) | 29/29 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797587390000, "evento_mais_recente_min": 11.8} |
| PTWC Atom (tsunami.gov) | 29/29 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 29/29 | 0.1 | não | {"itens": 1, "titulos": ["45 miles NW of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 29/29 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 29/29 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 29/29 | 0.3 | * | {"alertas": 427, "tipos": 28, "de_interesse": {"High Wind Warning": 10, "High Wind Watch": 3, "Lake Wind Advisory": 1, "Coastal Flood Advisory": 10, "Coastal Fl |
| Meteoalarm Alemanha (CAP) | 21/29 | 17.6 | não | {"alertas": 144} |
| INMET Alert-AS (RSS) | 25/29 | 2.4 | não | {"itens": 78, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempesta |
| WMO SWIC (json) | 29/29 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 27/27 | 3.4 | não | {"arquivos": 4900, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261215", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1596143"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261215", "atraso_dias": 2, "tamanho_bytes": "11050508", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-17T05:59:59Z", "atraso_h": 5.2, "arquivos_listados": 360}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.02, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/351/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/350/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

