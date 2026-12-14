# Answer A – Session State (3 points)

**Scenario recap**
- Alice logs in at `https://www.bob.example.com` with username `alice.muster@gmail.com` and password `TuXbA#4dnA6339mp`.
- The server creates a session identifier using the function `create_session_id` shown above and stores it in a cookie named `sid`.  The generated value for Alice is `d6826fb6b31de8f6`.

---

## How Eve can impersonate Alice without access to Alice’s device

1. **Predictability of the session identifier**
   - The function builds the **only source of entropy** from `time.time()`, i.e. the current Unix timestamp in seconds.
   - The timestamp is completely predictable: an attacker who knows roughly *when* the login took place can narrow the value down to a few seconds (or even a single second) because the server and the client share the same clock.
   - The hash input is `randomness + username`; the username is public (it appears in the login form and may be discovered via enumeration or social engineering).  Hence the attacker can compute the exact same input that the server used **if she knows the timestamp**.
   - The hash algorithm is SHA‑1, which is deterministic.  The server returns only the first 16 hexadecimal characters of the digest, which is a **fixed‑size, easily brute‑forced** substring of the hash.

2. **Eve’s offline computation**
   - Eve observes the network traffic or otherwise learns that Alice logs in at approximately *t* seconds since the epoch (e.g., by monitoring public activity, guessing typical login times, or by attempting logins of her own and measuring response times).
   - She enumerates the possible timestamps around *t* (e.g., `t‑5 … t+5`).  For each candidate timestamp she computes:
     ```python
     candidate = hashlib.sha1((str(candidate_timestamp) + "alice.muster@gmail.com").encode('utf8')).hexdigest()[:16]
     ```
   - The search space is at most a few dozen values, trivial for a modern CPU.
   - One of the generated values will match the real session identifier `d6826fb6b31de8f6`.

3. **Session hijacking via cookie injection**
   - Once Eve has the correct session identifier, she can **inject the cookie** `sid=d6826fb6b31de8f6` into her own browser (e.g., using the browser developer tools or a simple HTTP client).
   - The server treats any request that presents a valid, unexpired `sid` as an authenticated session belonging to Alice, because the session store does not bind the identifier to additional client data (IP address, user‑agent, etc.).
   - Consequently, Eve can now make authenticated requests to `https://www.bob.example.com` and act as Alice, gaining access to her account.

---

## Security implications
- The session identifier is **not random**; it is fully derived from a predictable timestamp and a known username.
- Exposing the timestamp or allowing an attacker to approximate the login time collapses the entropy to *≈ log₂(seconds‑range)* bits, which is far below the recommended ≥ 128 bits of entropy for session IDs.
- Proper mitigation requires using a **cryptographically secure random number generator** (e.g., `secrets.token_hex(16)`) and adding additional entropy that is unknown to an attacker.

---

**Conclusion** – By exploiting the deterministic, timestamp‑based construction of the session ID, Eve can compute Alice’s session token and replay it as a cookie, thereby impersonating Alice without any direct access to Alice’s device.
