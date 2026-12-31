# What run-weekly and run-breaking share. Each sources this file after setting job, the name
# that a failure notification shows, and sets root before it calls a function.

log() { printf '%s %s\n' "$(date '+%F %T')" "$*"; }

fail() {
  trap - ERR
  log "failed: $*"
  if command -v osascript > /dev/null; then
    osascript -e 'on run argv' -e 'display notification (item 1 of argv) with title "ai-trend-tracker"' \
      -e 'end run' "$job failed: $*" || true
  fi
  exit 1
}

# One run at a time, weekly or breaking: a run waits up to an hour for the other to end. A lock
# whose process has ended is taken over.
take_lock() {
  local pid waited=0
  mkdir -p "$root/.cache"
  lock="$root/.cache/run.lock"
  while ! mkdir "$lock" 2> /dev/null; do
    pid=$(cat "$lock/pid" 2> /dev/null || true)
    if [[ -z $pid ]] || ! kill -0 "$pid" 2> /dev/null; then
      log "taking over the lock of a run that ended without releasing it"
      break
    fi
    (( waited < 60 )) || fail "another run, process $pid, still holds $lock after an hour"
    (( waited > 0 )) || log "waiting for another run, process $pid"
    waited=$((waited + 1))
    sleep 60
  done
  echo $$ > "$lock/pid"
  trap 'rm -f "$lock/pid"; rmdir "$lock"' EXIT
}

update_clone() {
  [[ $(git branch --show-current) == master ]] || fail "the clone is not on master"
  [[ -z $(git status --porcelain) ]] || fail "the clone has uncommitted changes"
  git pull --ff-only --quiet
}

commit_and_push() {
  local message=$1
  shift
  git add -- "$@"
  if git diff --cached --quiet; then
    log "nothing to commit for: $message"
    return
  fi
  git commit --quiet -m "$message"
  if ! git push --quiet origin master; then
    git pull --rebase --quiet origin master || { git rebase --abort; fail "could not rebase on origin/master"; }
    git push --quiet origin master
  fi
  log "pushed: $message"
}
