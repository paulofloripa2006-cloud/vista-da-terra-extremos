#!/usr/bin/env bash
# Publica os registros da Fase 0 na branch "dados" (nunca na main, nunca force-push).
set -u
dir="$1"; msg="$2"
cd "$dir"
git config user.name "vista-da-terra-fase0"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
mkdir -p logs/execucoes
printf '{"utc":"%s","tarefa":"%s","git_kb":%s,"dados_kb":%s}\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$msg" "$(du -sk .git | cut -f1)" "$(du -sk --exclude=.git . | cut -f1)" >> "logs/execucoes/$(date -u +%Y-%m-%d)-${msg// /_}.jsonl"
git add -A
if git diff --cached --quiet; then echo "nada a publicar"; exit 0; fi
git commit -q -m "$msg"
for i in 1 2 3 4 5 6; do
  if git push -q origin HEAD:dados; then echo "publicado"; exit 0; fi
  sleep $(( (RANDOM % 15) + 5 ))
  if ! git pull -q --rebase origin dados; then git rebase --abort || true; fi
done
echo "falha ao publicar"; exit 1
