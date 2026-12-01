# NEXT

## Done (2026-12-01)
- Front door tests mock both upstream calls (patch `ingest.upstream.requests.post` with router side effects); suite runs green with or without servers up
- Fail-closed test stages judge down with `requests.ConnectionError` (503)
- `UpstreamRejected` exception in `upstream.py`; any 4xx from upstream is passed through by the front door
- New test: judge 401 comes back out of the front door as 401
- Confirmed log book starts fine from PyCharm after the import change
- Manual curl checks: happy path 200, stub down 503, wrong key 401

## Next
1. Tidy `tests/test_front_door.py`: drop the response-key TODO and unused `INTERNAL_KEY_HEADER, INTERNAL_KEY` import
2. Log book 4xx shouldn't pass through to the caller (a log book 401 means our own key is wrong); decide: judge-only passthrough, or log book stays 503
3. Don't leak internals in 503 errors (hosts, ports, URLs); log details, return a generic message
4. One-command start
5. README steps + docs, then tag v0.1
6. Status code cheat sheet doc (codes Warden uses)

## Notes
- Stub forwards the front door's key; it doesn't use its own
- Overriding `WARDEN_INTERNAL_KEY` in the stub's run config didn't take; check if the manual 401 test is needed again
- Use `-i` with curl to see status codes