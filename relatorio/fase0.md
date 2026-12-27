# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-27T13:37:21Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 71 | sucesso: 71 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.3 min, p90 13.3 min
- Última execução: 5232 estações | com temperatura 5183 | com rajada 234 | com neve 117 | SPECI 87 | com precipitação 583
- Formato lido: csv | linhas no cache 5232 | observações únicas 5232
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.4 min, p90 44.8 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3073, Europa 880, Asia 377, America do Sul 300, Africa 242, Oriente Medio 161, Oceania 70, Asia Norte/Siberia 40, Asia Central 32, Antartida 28, America Central/Caribe 27, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5534
- Estações que emitiram SPECI no período: 1919

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 55/55; globalbroker.inmet.gov.br 52/55; gb.wis.cma.cn 54/55; wis2globalbroker.nws.noaa.gov 0/55
- Escutas bem-sucedidas: 55 de 55
- Última escuta (20.0 min via globalbroker.meteo.fr): 3729 mensagens únicas, 2521 estações distintas, 71 centros publicadores
- Subtópicos: synop 2959, temp 409, ship 357, temp-ship 2, wind-profile-radar 2
- Latência (pubtime − datetime): mediana 5.4 min, p90 64.9 min
- Por região (estações da última escuta): America do Norte 1158, Africa 379, Europa 368, America do Sul 331, Oriente Medio 101, Asia 73, Oceania 52, Asia Norte/Siberia 26, America Central/Caribe 14, Asia Central 14, ? 4, Antartida 1
- Estações WIS2 distintas acumuladas: 7198
- Amostra BUFR SYNOP: baixados 20, decodificados 20; presença: temperatura 20, tmax_tmin 20, rajada 20, neve 20, precipitacao 20, tempo_presente 20
  - Falhas: URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 66/66 | 0.2 | não | {"estacoes": 804, "com_onda": 123, "com_rajada": 504, "ate_3h": 802, "idade_med_min": 49.0, "por_regiao": {"Asia": 22, "Africa": 5, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 66/66 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 66/66 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 66/66 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 66/66 | 0.6 | * | {"sistemas": 2, "ultimo_registro": "2026-12-24 00:00:00", "amostra": [["YANI", "SP"], ["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 66/66 | 2.1 | não | {} |
| Meteo-France La Reuniao | 61/66 | 1.0 | não | {} |
| BoM ciclones | 0/66 | 0.1 | não | HTTP 403 |
| Fiji Met | 66/66 | 5.8 | não | {} |
| Marinha do Brasil CHM | 0/66 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 66/66 | 0.6 | * | {"eventos": 923, "m7": 2, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1], [7.4, "274 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": [" |
| USGS feed 1 h (latencia) | 66/66 | 0.0 | * | {"eventos": 15, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798378607000, "evento_mais_recente_min": 3.0} |
| PTWC Atom (tsunami.gov) | 66/66 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 66/66 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 66/66 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 66/66 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 66/66 | 0.3 | * | {"alertas": 609, "tipos": 32, "de_interesse": {"Wind Advisory": 7, "High Wind Watch": 18, "Flood Warning": 59, "Coastal Flood Advisory": 13, "Flood Watch": 15,  |
| Meteoalarm Alemanha (CAP) | 58/66 | 10.5 | não | {"alertas": 176} |
| INMET Alert-AS (RSS) | 56/66 | 2.4 | não | {"itens": 104, "titulos": ["Aviso de Chuvas Intensas. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Te |
| WMO SWIC (json) | 65/66 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 64/64 | 3.4 | não | {"arquivos": 4921, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261225", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1594790"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261225", "atraso_dias": 2, "tamanho_bytes": "11177927", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-27T06:59:59Z", "atraso_h": 4.4, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.04, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/361/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/360/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

