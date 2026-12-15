**Answer – Question A (Session State, 3 pts)**  

---  

### 1. What the server uses as a session identifier  

The function `create_session_id` builds the value that is put into the cookie `sid`:

```python
def create_session_id(username, password):
    randomness = str(int(time.time()))            # current Unix time (seconds)
    hash = hashlib.sha1((randomness + username).encode("utf8"))
    return hash.hexdigest()[:16]                  # first 16 hex digits
```

* `randomness` is **not random** – it is simply the current Unix timestamp, i.e. a value that any external observer can guess with a precision of ± a few seconds.  
* The only secret that goes into the hash is the *username* (the password is **not** used at all).  
* The server stores the resulting 16‑character hex string as the session identifier and accepts it from the client in subsequent requests.

Consequently the session identifier is a *deterministic* function of **(timestamp, username)**.

---

### 2. How Eve can compute the same identifier  

Eve knows Alice’s public identifier – the e‑mail address `alice.muster@gmail.com`.  
She does **not** need to know Alice’s password, because the password is never mixed into the session ID.

If Eve can estimate the **time window** in which Alice performed the login, she can try every possible Unix‑second value in that window, compute the hash, and obtain the exact same 16‑character string that the server generated.

Typical steps for Eve:

| Step | Action | Rationale |
|------|--------|-----------|
| 1.   | Observe (or guess) when Alice logged in – e.g. “around 2026‑12‑15 14:23 UTC”. | The timestamp is accurate to seconds; a window of ± 30 s already gives only 61 candidates. |
| 2.   | For each candidate `t` in that window, compute `sha1(str(t) + "alice.muster@gmail.com")` and keep the first 16 hex digits. | This reproduces exactly the algorithm used by the server. |
| 3.   | Pick the value that matches the *known* session ID (`d6826fb6b31de8f6`) if she has observed it (e.g. via a leaked request or a man‑in‑the‑middle of a later request). | In a realistic attack Eve would already have seen the cookie once – e.g. through a CSRF‑leak, Referer header, or a separate request that echoed the cookie. |
| 4.   | Set a cookie `sid = <computed‑value>` in her own browser and issue requests to `https://www.bob.example.com`. | The server will look up the session table, find the entry that was created for Alice at that timestamp, and treat Eve as the authenticated user. |

Because the search space is tiny (at most a few hundred timestamps), the attack is trivial on any modern computer – it takes milliseconds.

---

### 3. Resulting impersonation  

When Eve sends a request with the forged `sid` cookie, the server’s session‑lookup routine (e.g. `session_store[sid] → user_record`) finds the entry that was created for Alice at the guessed time. The server therefore believes the request originates from Alice, granting her all the privileges of the logged‑in user.

Thus **Eve can fully impersonate Alice without ever possessing her password or physically accessing Alice’s device**; she only needs:

1. Alice’s username (public knowledge).  
2. An approximate login time (easy to infer from traffic patterns, social media, or simple observation).  
3. Knowledge of the session‑ID generation algorithm (visible in source code, open‑source project, or by reverse‑engineering).  

---

### 4. Why this is a design flaw  

* **Predictable “randomness”** – using `time.time()` as the sole source of entropy makes the identifier guessable.  
* **No secret ingredient** – the password is ignored, so the identifier does not depend on anything only Alice knows.  
* **Short identifier** – only the first 16 hex characters (64 bits) are used; even if the hash were secret, truncation reduces the space for brute‑force attacks.

A secure implementation should incorporate a **cryptographically strong random nonce** (e.g. `os.urandom(16)`) that is stored server‑side, or at least bind the session ID to a secret key via an HMAC.  

---

### 5. Summary (one‑sentence answer)

Eve can impersonate Alice by predicting the deterministic session ID – she combines Alice’s known username with an estimated Unix‑timestamp, computes the same SHA‑1 hash, and sends the resulting `sid` value as a cookie, because the server’s session identifier contains no secret, only predictable data.  