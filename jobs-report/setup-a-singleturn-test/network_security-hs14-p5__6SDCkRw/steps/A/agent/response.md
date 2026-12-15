

# Session ID Prediction & Session Hijacking

**Root Vulnerability: Negligible Entropy in Session Seed**  
The session ID is generated deterministically from a low-resolution timestamp (`int(time.time())`) concatenated with a known username. Truncating the epoch time to whole seconds provides at most a few seconds of practical entropy, which is cryptographically insufficient. A secure session ID requires unpredictable, high-entropy randomness (e.g., from a CSPRNG), whereas this implementation uses a fully predictable counter.

**Attack Vector: Trivial Brute-Force via Time Window**  
Eve knows the exact algorithm, the target username (`alice.muster@gmail.com`), and the session ID format. She can reconstruct the ID by iterating over possible timestamps in the vicinity of Alice's login. Even if Eve lacks exact login timing, she only needs to search a reasonable window (e.g., ±1 hour = 7,200 seconds). For each candidate timestamp $t$, she computes:
```
h = SHA1( str(int(t)) + "alice.muster@gmail.com" )
candidate = h.hexdigest()[:16]
```
A modern CPU can perform millions of SHA-1 hashes per second, so searching a multi-hour window takes milliseconds. Once `candidate` matches `d6826fb6b31de8f6`, Eve has recovered the valid session ID.

**Impersonation Mechanism: Cookie Injection**  
Web servers typically treat session cookies as sole credentials if no additional binding (IP address, User-Agent, TLS fingerprint, or server-side token) is enforced. Once Eve possesses a valid `sid`, she configures her browser to send `Cookie: sid=d6826fb6b31de8f6` in subsequent HTTP requests to `https://www.bob.example.com`. The server accepts the cookie, associates the request with Alice's authenticated session, and grants Eve full impersonation rights.

**Compounding Flaws**  
1. **Unused Password Parameter:** The `create_session_id` function ignores the `password` argument entirely. This means session IDs are generated independently of successful authentication verification, breaking the binding between identity and session state.
2. **Lack of Server-Side State:** The code implies a stateless session model relying purely on the cookie value. Without server-side validation (e.g., checking against an active session store, expiring sessions, or binding to request context), any predicted cookie is instantly accepted.

**Conclusion**  
Eve impersonates Alice by exploiting the deterministic, low-entropy session generation. She brute-forces the timestamp component within a small temporal window, obtains a valid session ID, and injects it as the `sid` cookie. The server's failure to bind sessions to additional request attributes or validate against a secure backend store allows seamless session hijacking.