for i in $(seq 1 30); do
  curl -sf http://localhost:3000/api/products && exit 0 # -f: non-zero on HTTP 4xx/5xx
  sleep 1
done
echo "TestMarket Lab did not start in time" >&2         # timed out -> fail the step
exit 1
