# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2027-01-02T15:29:41Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 93 | sucesso: 93 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.5 min, p90 13.3 min
- Última execução: 5050 estações | com temperatura 5004 | com rajada 246 | com neve 187 | SPECI 178 | com precipitação 222
- Formato lido: csv | linhas no cache 5050 | observações únicas 5050
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.6 min, p90 45.5 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 2968, Europa 876, Asia 400, America do Sul 266, Africa 234, Oriente Medio 130, Oceania 70, Asia Norte/Siberia 39, Asia Central 32, America Central/Caribe 22, Antartida 11, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5535
- Estações que emitiram SPECI no período: 1998

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 73/73; globalbroker.inmet.gov.br 69/73; gb.wis.cma.cn 72/73; wis2globalbroker.nws.noaa.gov 0/73
- Escutas bem-sucedidas: 73 de 73
- Última escuta (20.0 min via globalbroker.meteo.fr): 1722 mensagens únicas, 742 estações distintas, 37 centros publicadores
- Subtópicos: synop 1135, ship 534, temp 51, wind-profile-radar 2
- Latência (pubtime − datetime): mediana 21.4 min, p90 41.4 min
- Por região (estações da última escuta): America do Norte 284, Europa 164, America do Sul 140, Asia 63, Africa 45, Asia Central 16, America Central/Caribe 10, Asia Norte/Siberia 8, Oriente Medio 5, Oceania 4, ? 2, Antartida 1
- Estações WIS2 distintas acumuladas: 7306
- Amostra BUFR SYNOP: baixados 17, decodificados 17; presença: temperatura 17, tmax_tmin 17, rajada 17, neve 17, precipitacao 17, tempo_presente 17
  - Falhas: HTTP 403; HTTP 403; HTTP 403; HTTP 403; HTTP 403

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 87/87 | 0.2 | não | {"estacoes": 802, "com_onda": 128, "com_rajada": 503, "ate_3h": 802, "idade_med_min": 41.0, "por_regiao": {"Asia": 21, "Africa": 6, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 87/87 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 87/87 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 87/87 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 87/87 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 87/87 | 2.1 | não | {} |
| Meteo-France La Reuniao | 82/87 | 1.0 | não | {} |
| BoM ciclones | 0/87 | 0.1 | não | HTTP 403 |
| Fiji Met | 87/87 | 5.9 | não | {} |
| Marinha do Brasil CHM | 0/87 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 87/87 | 0.7 | * | {"eventos": 743, "m7": 1, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798903750000, "even |
| USGS feed 1 h (latencia) | 87/87 | 0.0 | * | {"eventos": 4, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798903709000, "evento_mais_recente_min": 4.8} |
| PTWC Atom (tsunami.gov) | 87/87 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 87/87 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 87/87 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 87/87 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 87/87 | 0.3 | * | {"alertas": 593, "tipos": 29, "de_interesse": {"Flood Warning": 45, "Wind Advisory": 17, "Flood Watch": 5, "High Wind Warning": 8, "Flood Advisory": 4, "Brisk W |
| Meteoalarm Alemanha (CAP) | 79/87 | 10.8 | não | {"alertas": 344} |
| INMET Alert-AS (RSS) | 77/87 | 2.4 | não | {"itens": 97, "titulos": ["Aviso de Acumulado de Chuva. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Chuvas Int |
| WMO SWIC (json) | 86/87 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 85/85 | 3.4 | não | {"arquivos": 4877, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261231", "preliminar": true, "atraso_dias": 2, "tamanho_bytes": "1595572"}`
- **CRW**: `{"ok": true, "via": "www.star.nesdis.noaa.gov", "ultimo": "20261231", "atraso_dias": 2, "tamanho_bytes": "11218865", "erddap_coastwatch": {"url": "https://coastwatch.noaa.gov/erddap/griddap/noaacrwsstaDaily.json?sea_surface_temperature_anomaly%5B(last)%5D%5B(0.0)%5D%5B(0.0)%5D", "status": 404, "erro": "HTTP 404"}}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2027-01-02T06:59:59Z", "atraso_h": 4.7, "arquivos_listados": 372}, "final": {"ok": true, "anos": ["2023", "2024", "2025"], "ultimo_ano": "2025", "ultimo_mes": "09"}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.1, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2027/002/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2027/001/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2025/ → 200 

