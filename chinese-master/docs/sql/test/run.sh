#!/usr/bin/env bash
# Chạy thử toàn bộ schema trên một PostgreSQL ≥ 15 trống. Dùng biến PGHOST, PGPORT, PGUSER như psql.
#   test/run.sh          tạo lại cơ sở dữ liệu cm_test, nạp schema, seed rồi chạy mọi kiểm tra
set -euo pipefail
cd "$(dirname "$0")/.."
export PGDATABASE=cm_test PGOPTIONS='--client-min-messages=warning'
dropdb --if-exists cm_test; createdb cm_test
run() { psql -X -q -v ON_ERROR_STOP=1 "$@"; }
run -f test/00_supabase_stub.sql
for f in 0[1-6]_*.sql; do run -1 -f "$f"; done
run -f seed.sql
run -f test/10_checks.sql
bash test/20_concurrency.sh
echo "Tất cả kiểm tra đạt."
