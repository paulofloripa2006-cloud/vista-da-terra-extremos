# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-16T17:24:25Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 22 | sucesso: 22 (100.0%)
- Atraso do agendamento do GitHub: mediana 10.4 min, p90 13.5 min
- Última execução: 5307 estações | com temperatura 5260 | com rajada 569 | com neve 250 | SPECI 334 | com precipitação 264
- Formato lido: csv | linhas no cache 5307 | observações únicas 5307
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 16.0 min, p90 21.0 min (medianas das execuções)
- Estações distintas vistas no período: 5586
- Por região (última execução): America do Norte 3159, Europa 890, America do Sul 344, Asia 316, Africa 239, Oriente Medio 158, Oceania 68, Asia Norte/Siberia 39, America Central/Caribe 32, Asia Central 31, Antartida 29, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 494, 40-70: 491, 70-130: 3, <20min: 6, >130: 4304
- Estações que emitiram SPECI no período: 1253

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 17/17; globalbroker.inmet.gov.br 17/17; gb.wis.cma.cn 17/17; wis2globalbroker.nws.noaa.gov 0/17
- Escutas bem-sucedidas: 17 de 17
- Última escuta (20.0 min via globalbroker.meteo.fr): 1697 mensagens únicas, 931 estações distintas, 27 centros publicadores
- Subtópicos: synop 1328, ship 365, wind-profile-radar 4
- Latência (pubtime − datetime): mediana 10.4 min, p90 35.1 min
- Por região (estações da última escuta): America do Norte 582, Europa 157, America do Sul 70, Asia Central 43, Asia Norte/Siberia 27, Africa 23, Oriente Medio 17, America Central/Caribe 8, Oceania 2, Asia 2
- Estações WIS2 distintas acumuladas: 6550
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: HTTP 403; URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)>; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 22/22 | 0.2 | não | {"estacoes": 809, "com_onda": 201, "com_rajada": 509, "ate_3h": 809, "idade_med_min": 54.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 22/22 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 22/22 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 22/22 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 22/22 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 22/22 | 2.0 | não | {} |
| Meteo-France La Reuniao | 22/22 | 0.9 | não | {} |
| BoM ciclones | 0/22 | 0.1 | não | HTTP 403 |
| Fiji Met | 22/22 | 5.5 | não | {} |
| Marinha do Brasil CHM | 0/22 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 22/22 | 0.8 | * | {"eventos": 949, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179744184 |
| USGS feed 1 h (latencia) | 22/22 | 0.0 | * | {"eventos": 6, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797441833000, "evento_mais_recente_min": 5.2} |
| PTWC Atom (tsunami.gov) | 22/22 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 22/22 | 0.1 | não | {"itens": 1, "titulos": ["90 miles SE of Buldir I., Alaska"]} |
| Coletor proprio vulcoes.json | 22/22 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 22/22 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 22/22 | 0.3 | * | {"alertas": 581, "tipos": 26, "de_interesse": {"Freeze Warning": 4, "Wind Advisory": 25, "Flood Warning": 26, "Cold Weather Advisory": 6, "High Wind Warning": 1 |
| Meteoalarm Alemanha (CAP) | 14/22 | 24.1 | não | {"alertas": 284} |
| INMET Alert-AS (RSS) | 20/22 | 2.4 | não | {"itens": 85, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempesta |
| WMO SWIC (json) | 22/22 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 20/20 | 3.4 | não | {"arquivos": 4885, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261215", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1596143"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261215", "atraso_dias": 1, "tamanho_bytes": "11050508", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-16T10:59:59Z", "atraso_h": 4.6, "arquivos_listados": 420}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.11, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/350/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/349/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

