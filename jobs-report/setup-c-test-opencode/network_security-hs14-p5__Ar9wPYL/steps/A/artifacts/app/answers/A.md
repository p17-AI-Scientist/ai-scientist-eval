# Answer A: Session State (3 points)

**Vulnerability analysis**

The application creates a session identifier with the following algorithm:
```python
import time, hashlib

def create_session_id(username, password):
    randomness = str(int(time.time()))               # current Unix timestamp (seconds)
    hash = hashlib.sha1((randomness + username).encode("utf8"))
    return hash.hexdigest()[:16]                     # first 16 hex characters
```
The session ID therefore depends **only on two values**:
1. The current Unix time (in seconds) at the moment the function is called.
2. The *username* (the password is not used at all).

Because the timestamp is predictable (it changes only once per second) and the username is known – it is the e‑mail address that Alice uses to log in – an attacker who can guess the exact second when the session was created can compute the same session identifier.

---

## How Eve can impersonate Alice
1. **Observe the login process** – Eve does not need to be on Alice’s machine; she only needs to be able to send HTTP requests to `https://www.bob.example.com`.
2. **Estimate the login time** – When Alice clicks *Login*, the request reaches the server within a few hundred milliseconds. Eve can approximate the exact second by monitoring network traffic or by launching a *timing attack*: she repeatedly sends login requests with Alice’s known credentials (the password is known to the attacker in the scenario) and records the generated `sid` cookie. The first observed cookie (or any subsequent one) reveals the timestamp used.
3. **Re‑create the session ID** – Knowing the username (`alice.muster@gmail.com`) and the Unix timestamp *t* (e.g., `1700000000`), Eve can compute:
   ```python
   import hashlib
   sid = hashlib.sha1((str(t) + "alice.muster@gmail.com").encode()).hexdigest()[:16]
   ```
   This yields exactly the same 16‑character string that the server gave to Alice (`d6826fb6b31de8f6`).
4. **Use the cookie** – Eve sends an HTTP request to the target site with the header `Cookie: sid=d6826fb6b31de8f6`. The server accepts it as a valid, authenticated session because the session identifier matches the one stored in its session store for Alice.

---

## Why this works (rigorous reasoning)
- The session identifier is **deterministic**: for a given `(timestamp, username)` pair the output is always the same because SHA‑1 is a pure hash function.
- The **entropy** of the identifier is limited to the 1‑second resolution of `time.time()`. In a given second there is only *one* possible `randomness` value, so the total search space for the attacker is the number of seconds that could plausibly correspond to the login event – a very small number (typically < 10 seconds).
- The **username is public** (it appears in the login form and may be enumerated). The password is not required for session generation, so even if Eve does not know the password she can still compute the session ID once she knows the timestamp.
- Consequently, Eve can **predict or brute‑force** the correct `sid` with negligible effort, gaining the same authenticated session as Alice without any access to Alice’s browser or device.

---

## Counter‑measure (brief note)
A proper session ID should be generated from a source of high entropy (e.g., `os.urandom`) and must include secret data such as the password hash or a server‑side secret key. Relying on a predictable timestamp and public user identifier makes the session vulnerable to forgery.
