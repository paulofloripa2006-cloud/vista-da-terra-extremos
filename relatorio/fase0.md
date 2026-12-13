# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-13T08:00:26Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 17 | sucesso: 17 (100.0%)
- Atraso do agendamento do GitHub: mediana 11.0 min, p90 13.4 min
- Última execução: 5026 estações | com temperatura 4987 | com rajada 584 | com neve 240 | SPECI 274 | com precipitação 262
- Formato lido: csv | linhas no cache 5026 | observações únicas 5026
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 10.9 min, p90 13.4 min (medianas das execuções)
- Estações distintas vistas no período: 5443
- Por região (última execução): America do Norte 3000, Europa 852, Asia 405, Africa 234, America do Sul 202, Oriente Medio 150, Oceania 70, Asia Norte/Siberia 40, Asia Central 32, Antartida 23, America Central/Caribe 16, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 1613, 40-70: 3389, 70-130: 44, <20min: 68, >130: 15
- Estações que emitiram SPECI no período: 752

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 12/12; globalbroker.inmet.gov.br 12/12; gb.wis.cma.cn 12/12; wis2globalbroker.nws.noaa.gov 0/12
- Escutas bem-sucedidas: 12 de 12
- Última escuta (20.0 min via globalbroker.meteo.fr): 5511 mensagens únicas, 3247 estações distintas, 59 centros publicadores
- Subtópicos: synop 4376, ship 897, temp 236, wind-profile-radar 2
- Latência (pubtime − datetime): mediana 21.1 min, p90 36.0 min
- Por região (estações da última escuta): Asia 673, America do Sul 618, Europa 589, America do Norte 359, Asia Norte/Siberia 336, Oriente Medio 300, Asia Central 189, Africa 168, America Central/Caribe 9, Oceania 3, Antartida 3
- Estações WIS2 distintas acumuladas: 6160
- Amostra BUFR SYNOP: baixados 18, decodificados 18; presença: temperatura 18, tmax_tmin 18, rajada 18, neve 18, precipitacao 18, tempo_presente 18
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)>; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 17/17 | 0.2 | não | {"estacoes": 783, "com_onda": 159, "com_rajada": 520, "ate_3h": 779, "idade_med_min": 42.0, "por_regiao": {"Asia": 22, "Africa": 5, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 17/17 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 17/17 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 17/17 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 17/17 | 0.3 | * | {"sistemas": 3, "ultimo_registro": "2026-12-10 00:00:00", "amostra": [["BERTRAND", "SI"], ["XAVIER", "SP"], ["KAANI", "NI"]]} |
| IMD RSMC Nova Delhi | 17/17 | 2.1 | não | {} |
| Meteo-France La Reuniao | 17/17 | 0.9 | não | {} |
| BoM ciclones | 0/17 | 0.1 | não | HTTP 403 |
| Fiji Met | 17/17 | 5.3 | não | {} |
| Marinha do Brasil CHM | 0/17 | 0.1 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 17/17 | 0.6 | * | {"eventos": 945, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179714882 |
| USGS feed 1 h (latencia) | 17/17 | 0.0 | * | {"eventos": 11, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797148767000, "evento_mais_recente_min": 15.1} |
| PTWC Atom (tsunami.gov) | 17/17 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 17/17 | 0.1 | não | {"itens": 1, "titulos": ["45 miles E of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 17/17 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 17/17 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 17/17 | 0.3 | * | {"alertas": 620, "tipos": 28, "de_interesse": {"Wind Advisory": 24, "Flood Warning": 10, "High Wind Warning": 7, "Freeze Warning": 7, "Cold Weather Advisory": 6 |
| Meteoalarm Alemanha (CAP) | 9/17 | 39.7 | não | {"alertas": 465} |
| INMET Alert-AS (RSS) | 15/17 | 2.3 | não | {"itens": 77, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 17/17 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 15/15 | 3.4 | não | {"arquivos": 4910, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261211", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1571569"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261211", "atraso_dias": 1, "tamanho_bytes": "11039388", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": null, "erro": "TimeoutError: The read operation timed out"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-12T18:59:59Z", "atraso_h": 5.0, "arquivos_listados": 516}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": null, "bytes": 0, "segundos": 0.1, "erro": "URLError: <urlopen error [Errno 101] Network is unreachable>"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/346/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/345/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

