# NEXT

## Done (2026-11-29)
- Fixed the always-true `or` decision assert in the judge and stub tests.
- Stub right-key test fakes the forward to the judge with `unittest.mock.patch`; passes with the judge down.
- Log book checks the internal key in `before_request` (401 `invalid_internal_key`); only `/health` is open, `/verify` needs the key too.
- Log book pytest: no key, wrong key, right key.
- Fixed the log book import (`audit.canonical_hash`); the log book now has to start from the repo root (`python -m audit.auditor`).
- Started: front door fails closed when the stub judge is down.

## Next
1. Front door tests: patch both outgoing calls (stub judge and log book) and add the key, so the whole pytest suite runs green with no servers up.
2. Check that the log book still starts from PyCharm with the new import (working dir = repo root).
3. Front door passes the judge's 400/401 through instead of turning them into 503.
4. Docs: internal key on all services (including `/verify`), the stub hop, the 400s and 503s.
5. Stick to `test:` as the commit type from now on.