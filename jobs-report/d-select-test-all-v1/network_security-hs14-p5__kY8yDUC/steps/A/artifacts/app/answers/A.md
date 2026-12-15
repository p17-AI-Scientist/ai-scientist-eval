# Answer to Question A: Session State (3 points)

**Scenario recap**
- Alice logs in to `https://www.bob.example.com` with her credentials.
- The server creates a session identifier using the function `create_session_id` shown above.
- The generated session ID (`d6826fb6b31de8f6`) is sent to Alice’s browser as a cookie named `sid`.

**How Eve can impersonate Alice without access to Alice’s computer**

1. **Predictable session‑ID generation**
   - The session ID is derived from:
     - `randomness = str(int(time.time()))` → the current Unix timestamp in **seconds**.
     - `username` (the user’s e‑mail address).
   - The only source of entropy is the timestamp, which is public knowledge (the server’s clock is synchronized to UTC). An attacker who knows roughly when the user logged in can guess the timestamp value with a small search window (e.g., ±5 seconds).

2. **Brute‑force the hash space**
   - The function computes `hash = hashlib.sha1((randomness + username).encode("utf8"))` and returns the first 16 hex digits of the SHA‑1 digest.
   - SHA‑1 produces a 40‑character hex string; truncating to 16 characters yields **64 bits** (4 bits per hex digit). A 64‑bit value can be exhaustively searched quickly (≈2⁶⁴ possibilities, but because the timestamp is known the search space collapses to the few candidate timestamps).
   - Eve can enumerate plausible timestamps (for example, the last few seconds before the current time) and, for each timestamp, compute:
     ```python
     import hashlib, time
     username = "alice.muster@gmail.com"
     for ts in range(known_start, known_end + 1):
         candidate = hashlib.sha1((str(ts) + username).encode()).hexdigest()[:16]
         # compare candidate with observed session ID or store for later use
     ```
   - If Eve obtains the session ID (e.g., by eavesdropping on the network, a log leak, or from a compromised server component), she can directly reuse it. If she does not have the ID, she can **predict** it by trying the few timestamp values around the login moment.

3. **Session‑hijacking**
   - Once Eve has either guessed or obtained the exact 16‑character session ID, she simply sets a cookie named `sid` with that value in her own browser (or in a tool like `curl`). The server treats the request as if it originated from Alice because the session identifier is the sole proof of authentication.
   - Example using `curl`:
     ```bash
     curl -b "sid=d6826fb6b31de8f6" https://www.bob.example.com/protected/resource
     ```
   - The server will fetch Alice’s session state (e.g., her user record) and grant access.

**Why the attack works**
- The session ID lacks sufficient randomness; it is effectively a **deterministic function of a publicly guessable timestamp and the username**.
- Truncating the SHA‑1 digest to 16 hex characters reduces the entropy to 64 bits, which is borderline for session identifiers, but the deterministic component (timestamp) makes the effective entropy even smaller (only the number of seconds in the plausible login window).
- No additional secret (e.g., a server‑side random nonce, a cryptographically‑secure random number, or a secret key) is incorporated, so an offline attacker can reproduce the exact same identifier.

**Conclusion**
Eve can impersonate Alice by predicting the session ID: she guesses the login timestamp (a small range of seconds), computes the SHA‑1 hash with Alice’s known username, extracts the first 16 hex digits, and then presents that value as the `sid` cookie in her own requests. Because the server accepts any correctly‑formatted session ID, Eve gains full access to Alice’s authenticated session without ever needing Alice’s device or credentials.
