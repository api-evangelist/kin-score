#!/usr/bin/env bash
# The card sync must survive a transient S3 failure and still run the withdrawal step after it.
# On 2026-12-19 two of 59,757 uploads hit "Could not connect to the endpoint URL"; the single sync
# exited 1 under `set -e`, rebuild.sh all stopped before its gate/deploy/index, and the delisted-card
# withdrawal never ran. Stubs `aws` and `node` on PATH; nothing touches S3.
#   bash test-upload-retry.sh
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fail=0
run_case() {   # $1 = sync failures before success, $2 = attempts allowed, $3 = expected exit
  local fails="$1" attempts="$2" want="$3"
  local tmp; tmp="$(mktemp -d)"
  mkdir -p "$tmp/bin" "$tmp/cards"
  : > "$tmp/cards/live-co.png"
  echo 0 > "$tmp/n"
  cat > "$tmp/bin/aws" <<EOF
#!/usr/bin/env bash
case "\$1 \$2" in
  "s3 sync") n=\$(cat "$tmp/n"); echo \$((n+1)) > "$tmp/n"
             if [ "\$n" -lt "$fails" ]; then echo "upload failed: Could not connect to the endpoint URL" >&2; exit 1; fi ;;
  "s3 ls")   echo "2026-12-20 00:00:00 1 gone-co.png"; echo "2026-12-20 00:00:00 1 live-co.png" ;;
  "s3 rm")   echo "\$3" >> "$tmp/removed" ;;
esac
EOF
  printf '#!/usr/bin/env bash\necho gone-co\n' > "$tmp/bin/node"
  chmod +x "$tmp/bin/aws" "$tmp/bin/node"
  cp "$HERE/upload-cards.sh" "$tmp/upload-cards.sh"
  ( cd "$tmp" && PATH="$tmp/bin:$PATH" CARDS_DIR="$tmp/cards" SYNC_ATTEMPTS="$attempts" SYNC_BACKOFF=0 \
      bash ./upload-cards.sh >/dev/null 2>"$tmp/err" )
  local rc=$? syncs; syncs=$(cat "$tmp/n")
  local withdrew=no; grep -q 'gone-co.png' "$tmp/removed" 2>/dev/null && withdrew=yes
  local want_withdraw=no; [ "$want" = 0 ] && want_withdraw=yes
  if [ "$rc" = "$want" ] && [ "$withdrew" = "$want_withdraw" ]; then
    echo "ok   $fails transient failure(s), $attempts attempt(s): exit $rc after $syncs sync(s), withdrawal ran: $withdrew"
  else
    echo "FAIL $fails transient failure(s), $attempts attempt(s): exit $rc (want $want), withdrawal ran: $withdrew (want $want_withdraw)"
    sed 's/^/     /' "$tmp/err"; fail=1
  fi
  rm -rf "$tmp"
}
run_case 0 3 0   # clean run
run_case 1 3 0   # the 2026-12-19 failure: one bad sync, the retry completes, withdrawal still runs
run_case 2 3 0   # two in a row
run_case 3 3 1   # persistent: gives up after every attempt, and stops before withdrawing
exit $fail
