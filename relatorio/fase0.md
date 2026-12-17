# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-17T00:20:28Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 23 | sucesso: 23 (100.0%)
- Atraso do agendamento do GitHub: mediana 11.0 min, p90 13.5 min
- Última execução: 5211 estações | com temperatura 5165 | com rajada 846 | com neve 244 | SPECI 164 | com precipitação 294
- Formato lido: csv | linhas no cache 5211 | observações únicas 5211
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 16.2 min, p90 21.2 min (medianas das execuções)
- Estações distintas vistas no período: 5595
- Por região (última execução): America do Norte 3191, Europa 814, America do Sul 340, Asia 316, Africa 204, Oriente Medio 140, Oceania 77, Asia Norte/Siberia 38, America Central/Caribe 32, Antartida 29, Asia Central 28, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 444, 40-70: 274, 70-130: 2, <20min: 1, >130: 4594
- Estações que emitiram SPECI no período: 1283

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 18/18; globalbroker.inmet.gov.br 18/18; gb.wis.cma.cn 18/18; wis2globalbroker.nws.noaa.gov 0/18
- Escutas bem-sucedidas: 18 de 18
- Última escuta (20.0 min via globalbroker.meteo.fr): 2775 mensagens únicas, 1545 estações distintas, 35 centros publicadores
- Subtópicos: synop 2180, ship 587, wind-profile-radar 4, temp 3, wind-profile 1
- Latência (pubtime − datetime): mediana 20.1 min, p90 30.7 min
- Por região (estações da última escuta): America do Sul 584, America do Norte 525, Europa 158, Africa 125, Asia 57, Asia Central 44, Asia Norte/Siberia 27, Oriente Medio 16, America Central/Caribe 7, Oceania 2
- Estações WIS2 distintas acumuladas: 6564
- Amostra BUFR SYNOP: baixados 18, decodificados 18; presença: temperatura 18, tmax_tmin 17, rajada 18, neve 14, precipitacao 17, tempo_presente 17
  - Falhas: HTTP 403; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 23/23 | 0.2 | não | {"estacoes": 804, "com_onda": 194, "com_rajada": 509, "ate_3h": 804, "idade_med_min": 49.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 23/23 | 0.2 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 23/23 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 23/23 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 23/23 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-13 00:00:00", "amostra": [["BERTRAND", "SI"], ["KAANI", "NI"], ["YANI", "SP"]]} |
| IMD RSMC Nova Delhi | 23/23 | 2.1 | não | {} |
| Meteo-France La Reuniao | 23/23 | 0.9 | não | {} |
| BoM ciclones | 0/23 | 0.1 | não | HTTP 403 |
| Fiji Met | 23/23 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/23 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 23/23 | 0.8 | * | {"eventos": 923, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179746673 |
| USGS feed 1 h (latencia) | 23/23 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797466680000, "evento_mais_recente_min": 10.6} |
| PTWC Atom (tsunami.gov) | 23/23 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 23/23 | 0.1 | não | {"itens": 1, "titulos": ["45 miles NW of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 23/23 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 23/23 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 23/23 | 0.3 | * | {"alertas": 677, "tipos": 28, "de_interesse": {"Wind Advisory": 10, "Flood Watch": 1, "High Wind Warning": 2, "High Wind Watch": 5, "Flood Warning": 25, "Blizza |
| Meteoalarm Alemanha (CAP) | 15/23 | 24.2 | não | {"alertas": 285} |
| INMET Alert-AS (RSS) | 20/23 | 2.4 | não | {"itens": 85, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempesta |
| WMO SWIC (json) | 23/23 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 21/21 | 3.4 | não | {"arquivos": 4919, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

