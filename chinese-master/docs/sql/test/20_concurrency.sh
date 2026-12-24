#!/usr/bin/env bash
# Hai việc chạy cùng lúc: không vượt ngân sách, không bỏ sót khi đồng bộ.
set -euo pipefail
q() { psql -X -q -A -t -v ON_ERROR_STOP=1 -c "$1"; }
U=$(q "select md5('binh')::uuid")
q "update private.ai_limits set monthly_usd = 0.10, daily_requests = null where plan = 'personal'"
for _ in $(seq 20); do q "select public.ai_reserve('$U', 'tutor', 'openai', 'test', 0.01)" >/dev/null 2>&1 & done; wait
n=$(q "select count(*) from private.ai_requests where user_id = '$U'"); r=$(q "select reserved_usd from private.ai_usage where user_id = '$U'")
[ "$n" = 10 ] && [ "$r" = 0.100000 ] || { echo "HỎNG: 20 lượt cùng lúc giữ được $n lượt, $r USD"; exit 1; }
echo "đạt: 20 lượt gọi cùng lúc, trần 10 lượt → đúng 10 lượt qua"

# A ghi trước nhưng commit sau; B phải chờ. Máy kéo trong lúc đó không được thấy số lớn hơn số còn treo.
J="select set_config('request.jwt.claims', json_build_object('sub', '$U')::text, false);"
base=$(q "select version from private.sync_state where user_id = '$U'")
( q "begin; update public.user_settings set theme = 'dark' where user_id = '$U'; select pg_sleep(1.5); commit;" >/dev/null ) & sleep 0.4
( q "insert into public.saved_words (user_id, word_id) select '$U', id from public.words where hanzi = '你';" >/dev/null ) & sleep 0.4
mid=$(q "$J set role authenticated; select coalesce(max(sync_version), 0) from public.sync_pull($base)" | tail -1)
wait
all=$(q "$J set role authenticated; select string_agg(entity, ',' order by sync_version) from public.sync_pull($base)" | tail -1)
[ "$mid" = 0 ] && [ "$all" = "user_settings,saved_words" ] || { echo "HỎNG: giữa chừng thấy $mid, sau cùng thấy $all"; exit 1; }
echo "đạt: đồng bộ theo con trỏ không bỏ sót khi hai máy ghi cùng lúc"
