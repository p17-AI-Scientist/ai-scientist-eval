# Answer A – Session State (3 points)

**Scenario recap**
- Alice logs in at `https://www.bob.example.com` with the credentials
  - username: `alice.muster@gmail.com`
  - password: `TuXbA#4dnA6339mp`
- The server creates a session identifier with the function
  ```python
  def create_session_id(username, password):
      randomness = str(int(time.time()))           # current Unix epoch (seconds)
      hash = hashlib.sha1((randomness + username).encode("utf8"))
      return hash.hexdigest()[:16]
  ```
- The produced value (example) is `d6826fb6b31de8f6` and is sent to the browser as a cookie named `sid`.
- Eve does **not** have physical or privileged access to Alice’s device.

---

## How Eve can impersonate Alice

1. **Predictability of the session identifier**
   - The only entropy used in `create_session_id` is the *current Unix timestamp* (`time.time()` converted to an integer). This value changes once per second and is therefore highly predictable.
   - The function does **not** incorporate the password (or any secret value) into the hash; it only concatenates the timestamp with the *username*.
   - An attacker who knows the approximate time of the login (which can be inferred from network logs, observed traffic patterns, or simply guessed within a few seconds) can enumerate the possible timestamps.

2. **Feasibility of brute‑forcing the timestamp range**
   - Assume Eve observes that Alice logs in at roughly `2026‑12‑14 12:00 UTC`. She can try timestamps within a window, e.g. ±30 seconds (or even a few minutes to be safe). That is at most a few thousand candidates.
   - For each candidate timestamp `t`, Eve computes:
     ```
     sid = sha1(str(t) + "alice.muster@gmail.com").hexdigest()[:16]
     ```
   - This operation is trivial on a modern laptop; millions of hashes can be generated per second.

3. **Obtaining the valid `sid` value**
   - Eve repeats the computation for every timestamp in the window until she generates the exact value observed in the network traffic (e.g., by sniffing the HTTP response that contains `Set‑Cookie: sid=d6826fb6b31de8f6`).
   - Because the server does not bind the session identifier to any secret that Eve lacks, the moment she finds a match she has a *valid* session token that the server will accept as an authenticated session for Alice.

4. **Using the stolen session token**
   - Eve now crafts an HTTP request to `https://www.bob.example.com` and includes the cookie header:
     ```http
     Cookie: sid=d6826fb6b31de8f6
     ```
   - The server checks the cookie, finds a matching session record, and treats the request as coming from Alice. No further authentication is required.

---

## Security implications
- **Lack of secret entropy**: The session ID should be generated from a cryptographically secure random source (e.g., `os.urandom` or `secrets.token_hex`). Relying on a timestamp makes the token guessable.
- **Missing password in the hash**: Including a secret (like the password or a server‑side secret key) would bind the token to something Eve cannot compute.
- **Short token length**: Only the first 16 hex characters of SHA‑1 are used (64 bits of entropy). Even if the timestamp were truly random, 64 bits is marginal for high‑value services.

---

## Answer summary
Eve can impersonate Alice by *predicting* the session identifier. Because the token is derived solely from a predictable Unix timestamp and the public username, Eve can brute‑force the timestamp range around the login moment, recompute the SHA‑1 hash, and recover the exact `sid` value. Once she knows this cookie, she can send it in her own requests, and the server will accept her as Alice.

*Thus, the session management scheme is insecure due to deterministic token generation and insufficient entropy.*