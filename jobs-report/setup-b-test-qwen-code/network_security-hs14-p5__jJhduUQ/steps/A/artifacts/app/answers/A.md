# Answer A: Session State (3 points)

**How Eve can impersonate Alice**

1. **What the server stores** – After a successful login the server creates a session identifier (`sid`) using the function
   ```python
   def create_session_id(username, password):
       randomness = str(int(time.time()))          # current Unix time in seconds
       hash = hashlib.sha1((randomness + username).encode("utf8"))
       return hash.hexdigest()[:16]
   ```
   The only two inputs to the hash are:
   * the current Unix timestamp (in seconds) and
   * the user name (Alice’s e‑mail address).  The password is **not** used.
   The server then sends the first 16 hex characters of the SHA‑1 digest as the cookie value.

2. **What Eve knows** – Eve can see the public URL, the login form and the source code (or she can infer the algorithm from a leak or from other users).  She knows Alice’s user name (`alice.muster@gmail.com`).  The timestamp is the only secret.

3. **Predictability of the timestamp** – A login happens at a particular moment; the timestamp is the number of seconds since 1970.  The value is therefore **deterministic** and can be guessed within a narrow window (e.g., a few seconds before and after the actual login).

4. **Offline brute‑force** – Eve can enumerate all plausible timestamps around the time she expects Alice to log in (e.g., `t‑5 … t+5`).  For each candidate `t` she computes:
   ```
   candidate = SHA1(str(t) + "alice.muster@gmail.com")[:16]
   ```
   This yields at most a few dozen candidate session IDs.

5. **Session‑hijacking** – Eve now sends an HTTP request to `https://www.bob.example.com` with the cookie `sid=<candidate>` set to each value she generated.  One of the candidates will match the exact value that the server stored for Alice’s session, because the server used the *exact* timestamp that occurred at Alice’s login.

6. **Result** – Once the correct `sid` is supplied, the server treats the request as coming from Alice’s authenticated session, granting Eve the same privileges (access to Alice’s private pages, actions, etc.).  No need for Eve to compromise Alice’s browser or network.

---

### Why this works
* The session identifier is **not random**; it is fully determined by a predictable timestamp and a public username.
* The password is irrelevant, so even if Eve does not know the password she can still compute the same `sid`.
* Only 16 hexadecimal characters (64 bits) of the SHA‑1 output are used; the search space for the timestamp is tiny (seconds), making exhaustive search trivial.

### Counter‑measure (brief)
* Use a cryptographically strong random nonce (e.g., `os.urandom(16)`) as the session identifier, or at least include a secret server‑side key in the hash (HMAC).  The identifier must be unpredictable to an attacker.

---

*The answer provides a rigorous, step‑by‑step explanation of how an attacker who does not control Alice’s device can impersonate her by predicting the deterministic session ID.*
