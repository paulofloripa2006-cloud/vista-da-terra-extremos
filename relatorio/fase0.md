# Vista da Terra — Observatório Mundial de Extremos — Fase 0

Relatório gerado automaticamente em 2027-01-02T07:50:53Z (UTC). Somente testes de acesso, cobertura e latência; nenhum evento é detectado.

## 1. METAR/SPECI (NOAA AWC)

- Execuções: 92 | sucesso: 92 (100.0%)
- Atraso do agendamento do GitHub: mediana 7.5 min, p90 13.3 min
- Última execução: 4938 estações | com temperatura 4894 | com rajada 267 | com neve 183 | SPECI 106 | com precipitação 228
- Formato lido: csv | linhas no cache 4938 | observações únicas 4938
- Latência (1ª aparição − horário da obs., resolução 15 min): mediana 26.8 min, p90 45.7 min (medianas das execuções)
- Estações distintas vistas no período: 5628
- Por região (última execução): America do Norte 3078, Europa 792, Asia 391, America do Sul 221, Africa 153, Oriente Medio 126, Oceania 75, Asia Norte/Siberia 38, Asia Central 32, America Central/Caribe 21, Antartida 9, ? 2
- Intervalo dominante entre relatórios (estações com ≥3 intervalos): >130: 5537
- Estações que emitiram SPECI no período: 1997

## 2. WMO WIS 2.0 (SYNOP/BUFR)

- Conexão com Global Brokers: globalbroker.meteo.fr 72/72; globalbroker.inmet.gov.br 68/72; gb.wis.cma.cn 71/72; wis2globalbroker.nws.noaa.gov 0/72
- Escutas bem-sucedidas: 72 de 72
- Última escuta (20.0 min via globalbroker.meteo.fr): 1683 mensagens únicas, 819 estações distintas, 34 centros publicadores
- Subtópicos: synop 1221, ship 461, wind-profile-radar 1
- Latência (pubtime − datetime): mediana 20.2 min, p90 35.1 min
- Por região (estações da última escuta): America do Norte 368, Europa 161, Asia 121, Asia Central 45, America do Sul 44, Africa 26, Asia Norte/Siberia 26, Oriente Medio 16, America Central/Caribe 8, Oceania 4
- Estações WIS2 distintas acumuladas: 7301
- Amostra BUFR SYNOP: baixados 20, decodificados 20; presença: temperatura 20, tmax_tmin 20, rajada 20, neve 20, precipitacao 20, tempo_presente 20
  - Falhas: HTTP 403; URLError: <urlopen error timed out>; HTTP 403; HTTP 403; URLError: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)>

## 3. Boias, ciclones oficiais, eventos planetários e alertas CAP

| Fonte | Sucesso | Resposta mediana (s) | CORS | Último conteúdo / erro |
|---|---|---|---|---|
| NDBC latest_obs | 86/86 | 0.2 | não | {"estacoes": 767, "com_onda": 125, "com_rajada": 503, "ate_3h": 766, "idade_med_min": 50.0, "por_regiao": {"Asia": 21, "Africa": 5, "America do Sul": 1, "Americ |
| NHC CurrentStorms | 86/86 | 0.1 | não | {"sistemas_ativos": 0, "nomes": []} |
| JTWC RSS | 86/86 | 0.2 | não | {"itens": 2, "titulos": ["JTWC TROPICAL CYCLONE INFORMATION FEED", "No Active Tropical Warnings in the Northwest Pacific, North Indian Ocean, Centra", "Current  |
| JMA bosai targetTc | 86/86 | 0.2 | * | {"itens": 0} |
| IBTrACS ACTIVE | 86/86 | 0.5 | * | {"sistemas": 1, "ultimo_registro": "2026-12-25 12:00:00", "amostra": [["ZITA", "SP"]]} |
| IMD RSMC Nova Delhi | 86/86 | 2.1 | não | {} |
| Meteo-France La Reuniao | 81/86 | 1.0 | não | {} |
| BoM ciclones | 0/86 | 0.1 | não | HTTP 403 |
| Fiji Met | 86/86 | 5.9 | não | {} |
| Marinha do Brasil CHM | 0/86 | 0.2 | não | HTTP 403 |
| USGS M4.0+ 30 dias (FDSN) | 86/86 | 0.7 | * | {"eventos": 738, "m7": 1, "m7_lista": [[7.1, "East of Hokkaido, Japan", "reviewed", 1]], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798876232000, "even |
| USGS feed 1 h (latencia) | 86/86 | 0.0 | * | {"eventos": 6, "m7": 0, "m7_lista": [], "tipos": ["earthquake"], "explosoes": 0, "gerado": 1798876221000, "evento_mais_recente_min": 6.7} |
| PTWC Atom (tsunami.gov) | 86/86 | 0.1 | não | {"itens": 1, "titulos": ["ABOUT 16 MILES EAST OF GUGUAN"]} |
| NTWC Atom (tsunami.gov) | 86/86 | 0.1 | não | {"itens": 1, "titulos": ["20 miles E of Yakutat, Alaska"]} |
| Coletor proprio vulcoes.json | 86/86 | 0.1 | * | {"chaves": ["schema", "writtenAt", "lastRunAt", "sources"], "itens": null} |
| Coletor proprio VAAC (vaac-data) | 86/86 | 0.1 | * | {"chaves": ["active", "closed", "collector", "conflicts", "experimental", "lastState", "pending", "rejected", "revision", "rules"], "itens": null} |
| NWS EUA (CAP) | 86/86 | 0.3 | * | {"alertas": 613, "tipos": 35, "de_interesse": {"High Wind Warning": 12, "Wind Advisory": 26, "Flood Advisory": 11, "Flood Watch": 18, "Coastal Flood Watch": 2,  |
| Meteoalarm Alemanha (CAP) | 78/86 | 10.5 | não | {"alertas": 318} |
| INMET Alert-AS (RSS) | 76/86 | 2.4 | não | {"itens": 91, "titulos": ["Aviso de Tempestade. Severidade Grau: Perigo Potencial", "Aviso de Baixa Umidade. Severidade Grau: Perigo Potencial", "Aviso de Acumu |
| WMO SWIC (json) | 85/86 | 0.6 | não | {"itens": 3} |
| BoM FTP anonimo oficial (produtos fwo) | 84/84 | 3.4 | não | {"arquivos": 4896, "amostra": ["IDA00009.png", "IDA00010.png", "IDA00012.png", "IDA00100.dat", "IDA00100.html", "IDA00101.html", "IDD10111.amoc", "IDD10111.pdf" |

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

