# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2026-12-12T18:38:26Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 1 | sucesso: 1 (100.0%)
- Atraso do agendamento do GitHub: mediana 13.4 min, p90 13.4 min
- Última execução: 5191 estações | com temperatura 5147 | com rajada 1167 | com neve 250 | SPECI 195 | com precipitação 298
- Formato lido: csv | linhas no cache 5191 | observações únicas 5191
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana — min, p90 — min (medianas das execuções)
- Estações distintas vistas no período: 5191
- Por região (última execução): America do Norte 3176, Europa 850, America do Sul 321, Asia 293, Africa 218, Oriente Medio 140, Oceania 68, Asia Norte/Siberia 38, America Central/Caribe 32, Asia Central 29, Antartida 24, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): 
- Estações que emitiram SPECI no período: 195

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Sem execuções ainda.

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 2/2 | 1.3 | não | {"estacoes": 809, "com_onda": 199, "com_rajada": 513, "ate_3h": 809, "idade_med_min": 49.0, "por_regiao": {"Asia": 20, "America do Sul": 1, "America do Norte":  |
| NHC CurrentStorms | 2/2 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 2/2 | 0.3 | não | {"itens": 4, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "Current Northwest Pacific/North Indian Ocean* Tropical Systems", "Current Central/Eastern Pa |
| JMA bosai targetTc | 2/2 | 0.3 | * | {"itens": 0} |
| IBTrACS ACTIVE | 2/2 | 0.5 | * | {"sistemas": 3, "ultimo_registro": "2026-12-10 00:00:00", "amostra": [["BERTRAND", "SI"], ["XAVIER", "SP"], ["KAANI", "NI"]]} |
| IMD RSMC Nova Delhi | 2/2 | 2.1 | não | {} |
| Meteo-France La Reuniao | 2/2 | 1.0 | não | {} |
| BoM ciclones | 0/2 | 0.1 | não | HTTP 403 |
| Fiji Met | 2/2 | 5.2 | não | {} |
| Marinha do Brasil CHM | 0/2 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 2/2 | 0.9 | * | {"eventos": 961, "m7": 1, "m7_lista": [[7.4, "295 km ESE of Attu Station, Alaska", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 179710065 |
| USGS feed 1 h (latencia) | 2/2 | 0.0 | * | {"eventos": 5, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1797100642000, "evento_mais_recente_min": 5.7} |
| PTWC Atom (tsunami.gov) | 2/2 | 0.1 | não | {"itens": 1, "titulos": ["CHIAPAS MEXICO"]} |
| NTWC Atom (tsunami.gov) | 2/2 | 0.1 | não | {"itens": 1, "titulos": ["45 miles E of Amchitka, Alaska"]} |
| Coletor proprio vulcoes.json | 2/2 | 0.2 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 2/2 | 0.2 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 2/2 | 0.4 | * | {"alertas": 575, "tipos": 25, "de_interesse": {"Freeze Watch": 6, "Wind Advisory": 23, "High Wind Warning": 9, "High Wind Watch": 1, "Cold Weather Advisory": 4, |
| Meteoalarm Alemanha (CAP) | 2/2 | 56.4 | não | {"alertas": 459} |
| INMET Alert-AS (RSS) | 2/2 | 2.7 | não | {"itens": 87, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo", "Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Tempestade. Severi |
| WMO SWIC (json) | 2/2 | 1.2 | não | {"itens": 3} |

## 4. Oceano, climatologia e satélite (testes diários)

- **OISST**: `{"ok": true, "ultimo": "20261211", "preliminar": true, "atraso_dias": 1, "tamanho_bytes": "1571569"}`
- **CRW**: `{"ok": false}`
- **GHCND**: `{"casamento_metar": {"estacoes_ativas": 0, "com_serie_longa_ate_10km": 0, "pct": null}, "casamento_wis2": {"estacoes_ativas": 0, "com_serie_longa_ate_10km": 0, "pct": null}, "ok": true, "base": "https://noaa-ghcn-pds.s3.amazonaws.com/", "estacoes_ghcnd": 133041, "com_tmax_tmin_desde_1991_ativas": 8324, "amostra_cobertura_1991_2020": {"n": 30, "falhas_download": 0, "mediana_pct": 85.1, "p25_pct": 34.0, "pct_estacoes_ge_80": 53.3}}`
- **GHCNH**: `{"ok": true}`
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.txt → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/doc/ghcnh-station-list.csv → 200 
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-station/ → 404 HTTP 404
  - https://www.ncei.noaa.gov/oa/global-historical-climatology-network/index.html → 200 
- **IMERG**: `{"token_configurado": false, "early": {"ok": true, "ultimo_fim_utc": "2026-12-12T13:59:59Z", "atraso_h": 4.5, "arquivos_listados": 456}, "final": {"ok": false}, "pps_nrt_sem_cadastro": {"url": "https://jsimpsonhttps.pps.eosdis.nasa.gov/imerg/gis/early/", "status": 401, "bytes": 0, "segundos": 0.15, "erro": "HTTP 401"}}`
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/346/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGHHE.07/2026/345/ → 200 
  - https://gpm1.gesdisc.eosdis.nasa.gov/data/GPM_L3/GPM_3IMERGDF.07/2026/ → 404 HTTP 404

