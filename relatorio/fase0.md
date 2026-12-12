# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-12T19:13:54Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 6 | sucesso: 6 (100.0%)
- Atraso do agendamento do GitHub: mediana 10.2 min, p90 12.4 min
- Última execução: 5171 estações | com temperatura 5123 | com rajada 1140 | com neve 240 | SPECI 113 | com precipitação 204
- Formato lido: csv | linhas no cache 5171 | observações únicas 5171
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 7.2 min, p90 12.2 min (medianas das execuções)
- Estações distintas vistas no período: 5231
- Por região (última execução): America do Norte 3171, Europa 847, America do Sul 322, Asia 280, Africa 215, Oriente Medio 142, Oceania 71, Asia Norte/Siberia 37, America Central/Caribe 30, Asia Central 29, Antartida 25, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 20-40: 4, <20min: 17
- Estações que emitiram SPECI no período: 298

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 1/1; globalbroker.inmet.gov.br 1/1; gb.wis.cma.cn 1/1; wis2globalbroker.nws.noaa.gov 0/1
- Escutas bem-sucedidas: 1 de 1
- Última escuta (20.0 min via globalbroker.meteo.fr): 3701 mensagens únicas, 2274 estações distintas, 37 centros publicadores
- Subtópicos: synop 3045, ship 633, temp 22, wind-profile 1
- Latência (pubtime − datetime): mediana 26.0 min, p90 280.3 min
- Por região (estações da última escuta): America do Norte 490, Asia Norte/Siberia 481, Asia 478, Oriente Medio 183, Europa 182, Asia Central 178, Africa 150, America do Sul 120, America Central/Caribe 9, Oceania 2, Antartida 1
- Estações WIS2 distintas acumuladas: 2274
- Amostra BUFR SYNOP: baixados 23, decodificados 23; presença: temperatura 23, tmax_tmin 23, rajada 23, neve 23, precipitacao 23, tempo_presente 23
  - Falhas: URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)>; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 6/6 | 0.2 | não | {"estacoes": 808, "com_onda": 129, "com_rajada": 515, "ate_3h": 807, "idade_med_min": 43.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 6/6 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 6/6 | 0.4 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 6/6 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 6/6 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-10 00:00:00", "amostra": [["BERTRAND", "SI"], ["XAVIER", "SP"], ["KAANI", "NI"]]} |
| IMD RSMC Nova Delhi | 6/6 | 2.1 | não | {} |
| Meteo-France La Reuniao | 6/6 | 1.0 | não | {} |
| BoM ciclones | 0/6 | 0.1 | não | HTTP 403 |
| Fiji Met | 6/6 | 3.8 | não | {} |
| Marinha do Brasil CHM | 0/6 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 6/6 | 0.6 | * | {"eventos": 962, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179710276 |
| USGS feed 1 h (latencia) | 6/6 | 0.0 | * | {"eventos": 7, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797102746000, "evento_mais_recente_min": 8.2} |
| PTWC Atom (tsunami.gov) | 6/6 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 6/6 | 0.1 | não | {"itens": 1, "titulos": ["45 miles E of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 6/6 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 6/6 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 6/6 | 0.3 | * | {"alertas": 583, "tipos": 24, "de_interesse": {"Freeze Watch": 6, "High Wind Warning": 8, "Wind Advisory": 24, "High Wind Watch": 1, "Cold Weather Advisory": 4, |
| Meteoalarm Alemanha (CAP) | 5/6 | 57.1 | não | {"alertas": 459} |
| INMET Alert-AS (RSS) | 6/6 | 2.4 | não | {"itens": 87, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 6/6 | 0.5 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 4/4 | 3.3 | não | {"arquivos": 4901, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261211", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1571569"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261211", "atraso_dias": 1, "tamanho_bytes": "11039388", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-12T13:59:59Z", "atraso_h": 5.2, "arquivos_listados": 456}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.27, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/346/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/345/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

