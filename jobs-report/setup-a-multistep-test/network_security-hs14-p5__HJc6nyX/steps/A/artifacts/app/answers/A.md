**Answer – Session State (3 pts)**  

---

### 1. What the server stores as the session identifier  

When Alice logs‑in the server executes  

```python
def create_session_id(username, password):
    randomness = str(int(time.time()))          # current Unix epoch seconds
    hash = hashlib.sha1((randomness + username).encode("utf8"))
    return hash.hexdigest()[:16]                # first 16 hex digits
```

Hence the **session ID (sid)** is the first 16 characters of  

\[
\text{sid}= \operatorname{hex}\bigl(\text{SHA‑1}(\,T\;\|\;U\,)\bigr)_{1..16},
\]

where  

* \(T =\) decimal representation of the current Unix time (seconds since 1970) at the instant the function is called,  
* \(U =\) Alice’s e‑mail address (`alice.muster@gmail.com`).  

The password is **not** used at all.

---

### 2. Information that Eve already knows  

* The **username** (`alice.muster@gmail.com`) is public – it appears on the login form and may be obtained from the site, social media, etc.  
* The **algorithm** that creates the SID is part of the source code (the exam gives it to us).  
* The **format** of the SID (`16` hexadecimal characters) is fixed.  

The only secret component is the **timestamp** `T`.  

---

### 3. Predictability of the timestamp  

`time.time()` returns the current Unix time with a **second** resolution.  
If Alice logs in at time \(t_{0}\) (seconds since 1970), the value of `randomness` will be the decimal string of \(t_{0}\).  

Even if Eve does not know the exact second, she can bound it:

* Eve can observe the approximate login time (e.g., “around 14:32 UTC”).  
* The possible values of \(t_{0}\) are therefore limited to a **small window** – e.g. \([t_{0}-30,\,t_{0}+30]\) seconds.  

A 60‑second window yields only **60** different timestamps, i.e. 60 candidate session IDs.

---

### 4. Eve’s attack strategy  

1. **Choose a time window.**  
   Assume Eve knows Alice logged in within the last few minutes (which is realistic if Eve monitors the site’s public activity or guesses a typical user schedule).  

2. **Enumerate all possible timestamps.**  
   For every integer \(t\) in the window compute  

   \[
   s(t)=\operatorname{hex}\bigl(\text{SHA‑1}( \text{str}(t)\;\|\;U )\bigr)_{1..16}.
   \]

3. **Test the generated IDs.**  
   *Eve does not need to send many requests:*  
   * She can open a browser (or a script) and set the cookie `sid` = `s(t)` for each candidate `t`.  
   * The server will accept the first candidate that matches the value stored in the session store for Alice (the one computed at login).  

4. **Result.**  
   As soon as Eve hits the correct `t`, the server treats her request as coming from Alice because the session store contains a record keyed by that exact SID.  
   Eve has **impersonated Alice** without ever seeing her traffic or stealing her cookie.

---

### 5. Complexity of the attack  

* **Time complexity:** \(O(|W|)\) where \(|W|\) is the size of the time window (e.g., ≤ 60).  
* **Network cost:** at most a few dozen HTTP requests – well below any rate‑limiting threshold.  
* **Success probability:** 1, because the correct timestamp is guaranteed to be in the window if the window covers the real login second.

Thus, the session identifier is **predictable** and **not secret**; the only “randomness” is the current second, which is easily guessed.

---

### 6. Why the attack works despite HTTPS  

HTTPS protects confidentiality **in transit**; it does **not** protect against an attacker who can **guess** a valid session token. Since the token is derived from public data and a low‑entropy timestamp, Eve does not need to break TLS – she only needs to compute the same token.

---

### 7. Counter‑measure (brief)  

Replace the timestamp‑only “randomness” with a cryptographically secure random value (e.g. `os.urandom(16)`) or use a server‑side session store that issues a **high‑entropy, unpredictable** session ID. Binding the SID to the password (or a hash of it) would also prevent this specific prediction attack because the password is secret.

---

**In summary**, Eve can impersonate Alice by exploiting the deterministic, low‑entropy construction of the session ID: she enumerates the few possible timestamps around the login moment, recomputes the corresponding SID, sets it as a cookie, and the server accepts her as the logged‑in user. This attack succeeds without any direct access to Alice’s device or network traffic.
