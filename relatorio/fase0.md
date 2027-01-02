# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2027-01-02T01:17:43Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 91 | sucesso: 91 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.6 min, p90 13.3 min
- Última execução: 4923 estações | com temperatura 4884 | com rajada 343 | com neve 144 | SPECI 275 | com precipitação 141
- Formato lido: csv | linhas no cache 4923 | observações únicas 4923
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.9 min, p90 45.5 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3081, Europa 797, Asia 310, America do Sul 267, Africa 160, Oriente Medio 126, Oceania 76, Asia Norte/Siberia 35, Asia Central 29, America Central/Caribe 28, Antartida 12, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5537
- Estações que emitiram SPECI no período: 1997

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 71/71; globalbroker.inmet.gov.br 67/71; gb.wis.cma.cn 70/71; wis2globalbroker.nws.noaa.gov 0/71
- Escutas bem-sucedidas: 71 de 71
- Última escuta (20.0 min via globalbroker.meteo.fr): 2537 mensagens únicas, 1914 estações distintas, 31 centros publicadores
- Subtópicos: synop 2183, ship 354
- Latência (pubtime − datetime): mediana 41.0 min, p90 50.2 min
- Por região (estações da última escuta): America do Sul 902, America do Norte 469, Asia Norte/Siberia 208, Europa 159, Asia 68, Africa 53, America Central/Caribe 41, Oriente Medio 9, Asia Central 5
- Estações WIS2 distintas acumuladas: 7294
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: HTTP 403; URLError: <urlopen error timed out>; HTTP 403; URLError: <urlopen error timed out>; URLError: <urlopen error timed out>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 85/85 | 0.2 | não | {"estacoes": 764, "com_onda": 133, "com_rajada": 501, "ate_3h": 764, "idade_med_min": 47.0, "por_regiao": {"Africa": 1, "Asia": 20, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 85/85 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 85/85 | 0.3 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 85/85 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 85/85 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 85/85 | 2.1 | não | {} |
| Meteo-France La Reuniao | 80/85 | 1.0 | não | {} |
| BoM ciclones | 0/85 | 0.1 | não | HTTP 403 |
| Fiji Met | 85/85 | 5.9 | não | {} |
| Marinha do Brasil CHM | 0/85 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 85/85 | 0.7 | * | {"eventos": 736, "m7": 1, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798852645000, "even |
| USGS feed 1 h (latencia) | 85/85 | 0.0 | * | {"eventos": 8, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798852620000, "evento_mais_recente_min": 19.6} |
| PTWC Atom (tsunami.gov) | 85/85 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 85/85 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 85/85 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 85/85 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 85/85 | 0.3 | * | {"alertas": 674, "tipos": 34, "de_interesse": {"Flood Warning": 53, "Flash Flood Warning": 12, "Coastal Flood Advisory": 10, "Flood Advisory": 18, "Brisk Wind A |
| Meteoalarm Alemanha (CAP) | 77/85 | 10.2 | não | {"alertas": 311} |
| INMET Alert-AS (RSS) | 75/85 | 2.4 | não | {"itens": 91, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Acumu |
| WMO SWIC (json) | 84/85 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 83/83 | 3.4 | não | {"arquivos": 4895, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

