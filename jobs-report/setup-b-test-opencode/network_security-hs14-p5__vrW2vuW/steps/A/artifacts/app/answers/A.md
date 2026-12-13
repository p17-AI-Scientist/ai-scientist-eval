# Answer A – Session State (3 points)

**Scenario**
- Alice logs in at `https://www.bob.example.com` with username **alice.muster@gmail.com** and password **TuXbA#4dnA6339mp**.
- The server creates a session identifier with the function
```python
import time, hashlib

def create_session_id(username, password):
    randomness = str(int(time.time()))          # current Unix timestamp (seconds)
    h = hashlib.sha1((randomness + username).encode("utf8"))
    return h.hexdigest()[:16]                    # first 16 hex characters
```
- The returned value (e.g., `d6826fb6b31de8f6`) is sent to Alice’s browser as a cookie named **sid**.

---

## Why the session ID is predictable
1. **Deterministic input** – The only inputs to the hash are
   - `randomness`: the current Unix timestamp **in seconds**, and
   - `username` (the attacker knows this because usernames are often public or can be guessed).
   The password is **not used** at all.
2. **Low entropy** – A Unix timestamp expressed in seconds has at most ~10‑digit decimal range. An attacker who can approximate the login time within a few minutes can enumerate a small set of possible timestamps.
3. **Hash truncation** – Only the first 16 hex characters (64 bits) of the SHA‑1 digest are kept, which does not add any secret randomness.

Thus the session identifier is *predictable* once the attacker knows the username and can estimate when the login occurred.

---

## Eve’s impersonation strategy (without touching Alice’s device)
1. **Obtain Alice’s username** – Public information (e.g., email address) is usually discoverable; Eve already knows it from the problem statement.
2. **Estimate the login time** – Eve can infer when Alice is likely to log in (e.g., typical work‑hours, recent activity logs if the site leaks timestamps, or by observing network traffic to the domain). Even a window of ± 5 minutes yields at most 600 candidate timestamps.
3. **Re‑create possible session IDs**
   ```python
   import hashlib, time
   username = "alice.muster@gmail.com"
   candidates = []
   for ts in range(estimated_ts-300, estimated_ts+301):
       h = hashlib.sha1((str(ts) + username).encode('utf8')).hexdigest()[:16]
       candidates.append(h)
   ```
   The list `candidates` contains every session identifier that could have been issued for Alice in that time window.
4. **Test the candidates** – Eve issues an HTTP request to `https://www.bob.example.com` with each candidate inserted as the `sid` cookie, e.g. using `curl`:
   ```bash
   for sid in $(cat candidates.txt); do
       curl -s -b "sid=$sid" https://www.bob.example.com/profile
   done
   ```
   The first response that returns Alice’s private page (or any page that indicates a logged‑in state) proves the correct session ID.
5. **Hijack the session** – Once the correct `sid` is found, Eve can reuse it indefinitely (or until the server expires the session) to act as Alice: read messages, perform transactions, etc.

---

## Security implications
- The design **fails to provide unpredictability**; a session token must be generated from a cryptographically secure random source (e.g., `os.urandom` or `secrets.token_hex`).
- Including only public data (username, timestamp) in the hash makes the token **guessable**. 
- The password being omitted from the token generation means the secret credential does not protect the session.

**Result:** Eve can impersonate Alice simply by predicting the session identifier, without needing any direct access to Alice’s machine or network traffic.

---

*Total points: 3 (explanation of predictability, step‑by‑step impersonation, and security analysis).*
