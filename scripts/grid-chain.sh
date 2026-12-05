#!/bin/bash
# grid-chain.sh TOMOKV_BIN (mainline ops, 3 Dec 2026; owner: full grid, 3 runs each, rerun link-limited cells on loopback,
# connection + payload sweeps, then profile every grid cell). Runs strictly one plan at a time with quickab. Every step logs
# "GRID ..." lines in endgame.log. A file HALT in v11-wave/paper3/steps/grid-chain.HALT stops before the next plan.
# Plans come from steps/mk-grid.py. The profiled pass writes to the HDD (raw perf data ~30 GB).
set -u
P=/home/user/Projects; L=$P/endgame.log; Q=$P/v11-wave/paper3/quickab; S=$P/v11-wave/paper3/steps
BIN=${1:?tomokv 1.1.6 binary}; NIC=$P/v11-wave/paper3/napi/nic-combo.sh; HDD=/mnt/hdd/quickab-runs
log(){ echo "[$(date +%H:%M:%S)] GRID $*" >> $L; }
halted(){ [ -e $S/grid-chain.HALT ] && { log "HALT file present; stopping before $1"; exit 0; }; }
busy(){ [ "$(ps -eo comm | grep -c -E '^(codex|tomokv|memtier_benchma|respgen|GarnetServer|dragonfly-x86_6|redis-server|cc1plus|make|ld)$')" -ne 0 ]; }
run(){  # run PLAN OUTDIR [extra quickab args...]
  local plan=$1 out=$2; shift 2
  halted "$plan"
  while busy; do sleep 30; done
  log "START $plan -> $out ($(grep -c -v '^#' $Q/plans/$plan.tsv) runs) $*"
  ( cd $Q && taskset -c 112-127 env PYTHONDONTWRITEBYTECODE=1 python3 quickab.py plans/$plan.tsv $out --nic-script $NIC --latency-histograms "$@" \
      > $out.log 2>&1 ); local rc=$?
  log "DONE $plan rc=$rc; non-ok $(awk -F'\t' 'NR>1 && $16!="ok"' $out/results.tsv 2>/dev/null | wc -l); free / $(df -BG --output=avail / | tail -n 1 | tr -d ' ')"
}
log "START chain (pid $$) binary $(basename $BIN) sha256 $(sha256sum $BIN | cut -c1-12)"
python3 $S/mk-grid.py $BIN $Q/plans > $S/grid-chain.mk.log 2>&1 || { log "REFUSED: mk-grid.py failed"; exit 1; }
# 1. network grid, three repeats (every cell's first run before any second run)
for r in 1 2 3; do run grid-r$r $Q/runs/grid-r$r; bash $S/upload-grid.sh "network grid repeat $r"; done
# 2. link-limited cells again on loopback, same three repeats
for r in 1 2 3; do
  ( cd $Q && python3 quickab-line.py runs/grid-r$r --write-loop-plan plans/gridloop-r$r.tsv > runs/gridloop-r$r.line.txt 2>&1 )
  if [ -s $Q/plans/gridloop-r$r.tsv ] && grep -q -v '^#' $Q/plans/gridloop-r$r.tsv; then run gridloop-r$r $Q/runs/gridloop-r$r; else log "no LINE rows in grid-r$r"; fi
done
bash $S/upload-grid.sh "loopback reruns of link-limited cells"
# 3. connection sweep and fixed-outstanding table (network), 16 cores
for r in 1 2 3; do run conn-r$r $Q/runs/conn-r$r; run budget-r$r $Q/runs/budget-r$r; done
bash $S/upload-grid.sh "connection sweep and fixed-outstanding table"
# 4. value sizes (loopback), 16 cores; the value size is a run-level option
for r in 1 2 3; do for v in 32 256 1024 4096; do run value-r$r $Q/runs/value-${v}-r$r --value-bytes $v; done; done
bash $S/upload-grid.sh "value-size sweep"
# 5. profiled pass over every grid cell (explanation only), raw data on the HDD
mkdir -p $HDD
run prof $Q/runs/prof --profile flat,c2c --profile-delete-raw
bash $S/upload-grid.sh "profiled pass"
log "DONE chain"
