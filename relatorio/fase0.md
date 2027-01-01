# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2027-01-01T20:01:39Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 90 | sucesso: 90 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.5 min, p90 13.3 min
- Última execução: 5111 estações | com temperatura 5068 | com rajada 412 | com neve 154 | SPECI 306 | com precipitação 144
- Formato lido: csv | linhas no cache 5111 | observações únicas 5111
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.8 min, p90 45.3 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3124, Europa 845, America do Sul 318, Asia 286, Africa 212, Oriente Medio 149, Oceania 68, Asia Norte/Siberia 36, America Central/Caribe 30, Asia Central 28, Antartida 13, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5542
- Estações que emitiram SPECI no período: 1997

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 70/70; globalbroker.inmet.gov.br 66/70; gb.wis.cma.cn 69/70; wis2globalbroker.nws.noaa.gov 0/70
- Escutas bem-sucedidas: 70 de 70
- Última escuta (20.0 min via globalbroker.meteo.fr): 3056 mensagens únicas, 2286 estações distintas, 38 centros publicadores
- Subtópicos: synop 2731, ship 315, temp 9, wind-profile-radar 1
- Latência (pubtime − datetime): mediana 8.8 min, p90 50.1 min
- Por região (estações da última escuta): America do Norte 981, America do Sul 872, Africa 164, Europa 162, Asia 52, America Central/Caribe 42, Asia Central 5, Asia Norte/Siberia 4, Antartida 3, Oriente Medio 1
- Estações WIS2 distintas acumuladas: 7275
- Amostra BUFR SYNOP: baixados 21, decodificados 21; presença: temperatura 21, tmax_tmin 21, rajada 21, neve 21, precipitacao 21, tempo_presente 21
  - Falhas: HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 84/84 | 0.2 | não | {"estacoes": 805, "com_onda": 173, "com_rajada": 506, "ate_3h": 797, "idade_med_min": 61.0, "por_regiao": {"Asia": 21, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 84/84 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 84/84 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 84/84 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 84/84 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 84/84 | 2.1 | não | {} |
| Meteo-France La Reuniao | 79/84 | 1.0 | não | {} |
| BoM ciclones | 0/84 | 0.1 | não | HTTP 403 |
| Fiji Met | 84/84 | 5.8 | não | {} |
| Marinha do Brasil CHM | 0/84 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 84/84 | 0.7 | * | {"eventos": 785, "m7": 1, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798833663000, "even |
| USGS feed 1 h (latencia) | 84/84 | 0.0 | * | {"eventos": 2, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798833655000, "evento_mais_recente_min": 24.6} |
| PTWC Atom (tsunami.gov) | 84/84 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 84/84 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 84/84 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 84/84 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 84/84 | 0.3 | * | {"alertas": 591, "tipos": 36, "de_interesse": {"Wind Advisory": 27, "High Wind Warning": 14, "Flash Flood Warning": 14, "Flood Warning": 52, "Flood Advisory": 1 |
| Meteoalarm Alemanha (CAP) | 76/84 | 10.2 | não | {"alertas": 340} |
| INMET Alert-AS (RSS) | 74/84 | 2.4 | não | {"itens": 100, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Acum |
| WMO SWIC (json) | 83/84 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 82/82 | 3.4 | não | {"arquivos": 4879, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261230", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1595132"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261230", "atraso_dias": 2, "tamanho_bytes": "11233674", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2027-01-01T07:59:59Z", "atraso_h": 5.1, "arquivos_listados": 384}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.06, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2027/001/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/365/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

