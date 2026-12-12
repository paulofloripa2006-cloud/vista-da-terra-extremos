# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-12T18:40:32Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 3 | sucesso: 3 (100.0%)
- Atraso do agendamento do GitHub: mediana 8.4 min, p90 13.4 min
- Última execução: 5172 estações | com temperatura 5129 | com rajada 1170 | com neve 247 | SPECI 234 | com precipitação 289
- Formato lido: csv | linhas no cache 5172 | observações únicas 5172
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 5.3 min, p90 10.3 min (medianas das execuções)
- Estações distintas vistas no período: 5207
- Por região (última execução): America do Norte 3179, Europa 848, America do Sul 319, Asia 289, Africa 208, Oriente Medio 140, Oceania 67, Asia Norte/Siberia 37, America Central/Caribe 30, Asia Central 29, Antartida 24, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 
- Estações que emitiram SPECI no período: 251

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Sem execuções ainda.

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 3/3 | 0.2 | não | {"estacoes": 809, "com_onda": 199, "com_rajada": 513, "ate_3h": 809, "idade_med_min": 51.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 3/3 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 3/3 | 0.4 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 3/3 | 0.1 | * | {"itens": 0} |
| IBTrACS ACTIVE | 3/3 | 0.6 | * | {"sistemas": 3, "ultimo_registro": "2026-12-10 00:00:00", "amostra": [["BERTRAND", "SI"], ["XAVIER", "SP"], ["KAANI", "NI"]]} |
| IMD RSMC Nova Delhi | 3/3 | 2.2 | não | {} |
| Meteo-France La Reuniao | 3/3 | 1.0 | não | {} |
| BoM ciclones | 0/3 | 0.1 | não | HTTP 403 |
| Fiji Met | 3/3 | 2.2 | não | {} |
| Marinha do Brasil CHM | 0/3 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 3/3 | 0.8 | * | {"eventos": 961, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179710074 |
| USGS feed 1 h (latencia) | 3/3 | 0.0 | * | {"eventos": 4, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797100706000, "evento_mais_recente_min": 7.2} |
| PTWC Atom (tsunami.gov) | 3/3 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 3/3 | 0.1 | não | {"itens": 1, "titulos": ["45 miles E of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 3/3 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 3/3 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 3/3 | 0.4 | * | {"alertas": 575, "tipos": 25, "de_interesse": {"Freeze Watch": 6, "Wind Advisory": 23, "High Wind Warning": 9, "High Wind Watch": 1, "Cold Weather Advisory": 4, |
| Meteoalarm Alemanha (CAP) | 3/3 | 65.4 | não | {"alertas": 459} |
| INMET Alert-AS (RSS) | 3/3 | 2.6 | não | {"itens": 87, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 3/3 | 0.4 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 1/1 | 3.5 | não | {"arquivos": 4872, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261211", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1571569"}`
- **CRW**: `{"ok": false}`
- **GHCND**: `{"ok": false, "erro": "TypeError: must be real number, not NoneType"}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-12T13:59:59Z", "atraso_h": 4.6, "arquivos_listados": 456}, "final": {"ok": false}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.18, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/346/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/345/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2026/ → 404 HTTP 404

