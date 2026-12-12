#!/usr/bin/env bash
# Publica painel_v1.json na branch "live" como UM UNICO commit (sem historico),
# para a branch nao crescer. So publica JSON valido; se o coletor falhar,
# o ultimo arquivo valido continua no ar.
set -eu
arq="$1"
python3 -c "import json,sys; d=json.load(open(sys.argv[1])); assert d.get('versao_esquema')" "$arq"
tmp="$(mktemp -d)"
cp "$arq" "$tmp/painel_v1.json"
cat > "$tmp/README.md" <<'TXT'
Branch gerada automaticamente pelo coletor da live Vista da Terra — Extremos Globais (V1 experimental).
Contem apenas o painel_v1.json mais recente (um unico commit, substituido a cada execucao).
TXT
cd "$tmp"
git init -q
git checkout -q --orphan live
git add -A
git -c user.name="vista-da-terra-live" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" \
  commit -q -m "painel $(date -u +%Y-%m-%dT%H:%MZ)"
git push -q -f "https://x-access-token:${GITHUB_TOKEN}@github.com/${GITHUB_REPOSITORY}.git" HEAD:live
echo "painel publicado"
