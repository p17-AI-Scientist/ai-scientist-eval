# Question A: Session State

## Vulnerability Analysis

The session ID generation scheme is fundamentally flawed due to two critical weaknesses:

### 1. The "randomness" is not random — it is a predictable timestamp

The function uses `int(time.time())`, which is the number of seconds since the Unix epoch. This value is entirely predictable: an attacker can estimate the current time to within a few seconds (or even a minute, if needed), and the search space is therefore at most on the order of seconds or minutes — not the ~2¹²⁸ entropy one would expect from a cryptographically secure random value.

### 2. No secret key is used — it is a plain hash, not a MAC

The session ID is computed as:

```
SID = SHA1(seconds_since_epoch + username)[:16]
```

This is a simple hash function, **not** a keyed hash (e.g., HMAC). A server-side secret is entirely absent from the computation. Consequently, **anyone** who knows the username and the timestamp can independently compute the exact same session ID.

## How Eve Impersonates Alice

Eve can forge Alice's session ID using the following steps:

1. **Determine Alice's username.** Eve learns `alice.muster@gmail.com` (this is typically sent in plaintext or can be obtained from the login page's expected format, network traffic, or any publicly associated data).

2. **Estimate the time of Alice's login.** Eve chooses a timestamp `t` close to the time Alice logged in. If Eve does not know the exact second, she can brute-force within a small window: even a ±60 second window yields only 121 candidate values.

3. **Compute the forged session ID.** For each candidate timestamp `t` (or just the most likely one), Eve computes:

   ```python
   import hashlib
   import time
   
   randomness = str(int(t))
   hash = hashlib.sha1((randomness + "alice.muster@gmail.com").encode("utf8"))
   forged_sid = hash.hexdigest()[:16]
   ```

4. **Authenticate as Alice.** Eve sets the `sid` cookie in her browser to the forged session ID and sends a request to `https://www.bob.example.com`. Since the session ID was correctly computed, the server accepts it, and Eve is authenticated as Alice.

## Why This Works

- The server recomputes or accepts the session ID based solely on the value provided in the cookie. There is no additional server-side secret to verify the integrity of the session ID.
- The 16 hex characters give only 2⁶⁴ possible values, but the effective search space under this attack is merely the number of seconds in the time window Eve is willing to try (e.g., 10⁻⁶⁴ is not the hardness — the hardness is ~O(seconds), which is trivially enumerable).
- No access to Alice's machine is needed; the attack is entirely remote.

## Conclusion

This session scheme fails because it confuses a one-way hash function with a keyed authentication mechanism. A correct design would use a **secret server-side key** combined with the timestamp and username via a **HMAC** (e.g., `HMAC-SHA256(secret_key, timestamp || username)`), so that an attacker who does not know the key cannot forge valid session IDs regardless of knowing the username and predicting the timestamp.
