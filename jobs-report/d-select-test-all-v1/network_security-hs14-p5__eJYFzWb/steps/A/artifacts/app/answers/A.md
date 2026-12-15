# Session State — Question A

## Attack: Predictable Session ID via Brute-Force on the Timestamp

Eve can impersonate Alice without access to Alice's computer by **recomputing the session ID** through a brute-force search over the timestamp used during its creation. This is possible because the session-ID generation function contains three critical flaws:

---

### Flaw 1: The password parameter is completely ignored

```python
def create_session_id(username, password):
    randomness = str(int(time.time()))
    hash = hashlib.sha1((randomness + username).encode("utf8"))
    return hash.hexdigest()[:16]
```

The `password` argument is never used. Anyone knowing *only* the username can obtain a valid session ID for that account. Eve does not need Alice's password (`TuXbA#4dnA6339mp`) at all.

---

### Flaw 2: The "randomness" is merely the Unix epoch timestamp

The function uses `str(int(time.time()))` — the number of seconds since 1970-01-01 00:00:00 UTC — as its sole source of randomness. This value is:

- **Deterministic**: it changes monotonically and is fully determined by wall-clock time.
- **Predictable**: if Eve can estimate when Alice logged in (to within any reasonable window), she can enumerate all candidate timestamps and recompute the session ID for each.

---

### Flaw 3: The username is known (an email address)

Alice's username is `alice.muster@gmail.com`, which is trivially known (it is her email). This makes the search space *only* the timestamp — not a combination of unknown secrets.

---

### Concrete attack procedure

Given that Eve knows:
- the username: `alice.muster@gmail.com`,
- the session ID format: `SHA1(randomness + username).hexdigest()[:16]`,
- the target session ID: `d6826fb6b31de8f6`,

Eve proceeds as follows:

1. **Estimate the login time.** Eve can narrow down when Alice logged in to some rough window (e.g., within the last 24 hours, or even longer). She does not need an exact second — only a search window.

2. **Enumerate all candidate timestamps.** For each candidate `t` in her window, Eve computes:
   ```
   sid_candidate = SHA1(str(t) + "alice.muster@gmail.com").hexdigest()[:16]
   ```

3. **Compare against the observed session ID.** When `sid_candidate == "d6826fb6b31de8f6"`, Eve has found Alice's actual session ID.

4. **Forge the cookie.** Eve sets `sid = d6826fb6b31de8f6` in her own browser and sends a request to `https://www.bob.example.com`. The server accepts it as a valid session for Alice, and Eve is authenticated as Alice.

---

### Why brute-force is trivial

A ±1-hour search window contains only `2 × 3600 + 1 = 7,201` candidates. A ±1-day window contains `172,801`. Even a ±1-year window has only ~31.5 million candidates. All of these can be exhausted in **fractions of a second** on modern hardware.

| Search window | Candidates | Time to exhaust |
|---|---|---|
| ±1 minute | 121 | < 1 ms |
| ±1 hour | 7,201 | < 10 ms |
| ±1 day | 172,801 | ~100 ms |
| ±1 year | ~31.5 M | ~2 s |

The effective entropy of the session ID is therefore **only 32–48 bits** (depending on the size of the time window Eve reasonably guesses), far below the ~80-bit minimum considered secure for session tokens.

---

### Summary

Eve impersonates Alice by exploiting the fact that the session ID is a deterministic function of a *publicly known* username and a *predictable* timestamp. She brute-forces the timestamp to recover the exact session ID and then replays it as her own `sid` cookie, gaining full access to Alice's authenticated session — all without Alice's password or access to Alice's computer.

---

### How to fix this (for completeness)

A proper session ID should be generated using a cryptographically secure random number generator, e.g., `secrets.token_hex(16)` in Python, which provides 128 bits of entropy and cannot be predicted or brute-forced.
