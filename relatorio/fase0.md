# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-16T06:00:27Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 21 | sucesso: 21 (100.0%)
- Atraso do agendamento do GitHub: mediana 11.0 min, p90 13.5 min
- Última execução: 4954 estações | com temperatura 4918 | com rajada 439 | com neve 221 | SPECI 267 | com precipitação 340
- Formato lido: csv | linhas no cache 4954 | observações únicas 4954
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 15.2 min, p90 20.2 min (medianas das execuções)
- Estações distintas vistas no período: 5533
- Por região (última execução): America do Norte 3030, Europa 793, Asia 409, America do Sul 211, Africa 174, Oriente Medio 141, Oceania 74, Asia Norte/Siberia 42, Asia Central 32, Antartida 25, America Central/Caribe 21, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 1250, 40-70: 1771, 70-130: 3, <20min: 14, >130: 2215
- Estações que emitiram SPECI no período: 1151

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 16/16; globalbroker.inmet.gov.br 16/16; gb.wis.cma.cn 16/16; wis2globalbroker.nws.noaa.gov 0/16
- Escutas bem-sucedidas: 16 de 16
- Última escuta (20.0 min via globalbroker.meteo.fr): 3616 mensagens únicas, 2262 estações distintas, 39 centros publicadores
- Subtópicos: synop 3066, ship 538, temp 9, wind-profile-radar 3
- Latência (pubtime − datetime): mediana 22.1 min, p90 37.1 min
- Por região (estações da última escuta): Europa 411, America do Norte 363, Asia 326, Asia Norte/Siberia 323, America do Sul 319, Asia Central 190, Oriente Medio 188, Africa 131, America Central/Caribe 8, Oceania 2, Antartida 1
- Estações WIS2 distintas acumuladas: 6532
- Amostra BUFR SYNOP: baixados 19, decodificados 19; presença: temperatura 19, tmax_tmin 19, rajada 19, neve 18, precipitacao 19, tempo_presente 19
  - Falhas: HTTP 403; HTTP 403; HTTP 429; HTTP 429; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 21/21 | 0.2 | não | {"estacoes": 771, "com_onda": 159, "com_rajada": 510, "ate_3h": 770, "idade_med_min": 42.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 21/21 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 21/21 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 21/21 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 21/21 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 21/21 | 2.1 | não | {} |
| Meteo-France La Reuniao | 21/21 | 0.9 | não | {} |
| BoM ciclones | 0/21 | 0.1 | não | HTTP 403 |
| Fiji Met | 21/21 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/21 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 21/21 | 0.8 | * | {"eventos": 930, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179740080 |
| USGS feed 1 h (latencia) | 21/21 | 0.0 | * | {"eventos": 7, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797400792000, "evento_mais_recente_min": 21.5} |
| PTWC Atom (tsunami.gov) | 21/21 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 21/21 | 0.1 | não | {"itens": 1, "titulos": ["90 miles SE of Buldir I., Alaska"]} |
| Coletor proprio vulcoes.json | 21/21 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 21/21 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 21/21 | 0.3 | * | {"alertas": 617, "tipos": 28, "de_interesse": {"High Wind Warning": 9, "Wind Advisory": 13, "Flood Warning": 35, "Freeze Warning": 8, "Cold Weather Advisory": 4 |
| Meteoalarm Alemanha (CAP) | 13/21 | 24.2 | não | {"alertas": 274} |
| INMET Alert-AS (RSS) | 19/21 | 2.3 | não | {"itens": 78, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: |
| WMO SWIC (json) | 21/21 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 19/19 | 3.4 | não | {"arquivos": 4929, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261214", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1592035"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261214", "atraso_dias": 2, "tamanho_bytes": "10992598", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-15T19:59:59Z", "atraso_h": 4.7, "arquivos_listados": 240}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.16, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/350/ → 404 HTTP 404
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/349/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

