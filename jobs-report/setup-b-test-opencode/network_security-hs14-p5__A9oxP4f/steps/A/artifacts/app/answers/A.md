# Question A: Session State Vulnerability

## Attack Vector: Offline Brute-Force via Predictable Session-ID Generation

Eve can impersonate Alice by **recapturing and replaying Alice's session ID** (`d6826fb6b31de8f6`) as a cookie named `sid` in her own browser. The fundamental vulnerability lies in the **predictability** of the session-ID generation algorithm, which allows Eve to either observe the cookie transit network (e.g., on an unencrypted or man-in-the-middle-compromised link) or **compute the session ID offline** without any network interception.

### Step 1: What Eve Knows

Eve knows the following information:

1. **The algorithm** (`create_session_id`) is part of the application's source code (or can be inferred via code review, decompilation, or as given in this exam).
2. **Alice's username**: `alice.muster@gmail.com`.
3. **The session ID format**: 16 hexadecimal characters derived from the first 16 digits of a SHA-1 digest.
4. **An approximate time** when Alice logged in (e.g., from a timestamped log, a security incident report, or simply Eve guessing within a reasonable window such as ±1 day).

### Step 2: The Vulnerability in the Algorithm

The session ID is computed as:

```
session_id = SHA1(str(int(time.time())) + username)[:16]
```

This construction has several critical weaknesses:

- **Low entropy in the "randomness" component**: `int(time.time())` is a Unix timestamp in **seconds**. A Unix timestamp has at most ~31 bits of entropy. If Eve restricts her brute-force search to a window of one day, she only needs to try 86,400 values (86,400 seconds ≈ 1 day). Even a ±1-hour window needs only 7,200 trials.
- **No server-side secret**: The computation uses no server-side secret or salt. The only inputs are the timestamp and the public username. This means the session ID is **fully deterministic** and **offline-computable** by anyone.
- **Short output**: A 16-digit hex string provides 64 bits of output space. While 64 bits alone would be infeasible to brute-force, the effective security is bounded by the ~31 bits of the timestamp, not by the 64-bit output.
- **SHA-1 is unsuitable**: SHA-1 should not be used for constructing security tokens. While SHA-1 is not practically breakable at the 16-digit-prefix level, it adds no security benefit over a simpler hash. More importantly, SHA-1 is cryptographically broken (collision attacks are practical), and it gives a false sense of security.

### Step 3: The Attack — Offline Brute-Force

Eve performs the following steps:

1. **Determine a time window** for Alice's login. Suppose Eve knows (or guesses) that Alice logged in between `t_start` and `t_end`. For instance, if the incident was reported within 24 hours, Eve considers `t_end - t_start = 86,400` seconds.

2. **For each candidate timestamp** `t` in that window, Eve computes:
   ```python
   hash = hashlib.sha1((str(t) + "alice.muster@gmail.com").encode("utf8"))
   candidate = hash.hexdigest()[:16]
   ```

3. **Compare** each `candidate` against the known session ID `d6826fb6b31de8f6`. When a match is found, Eve has recovered the exact session ID that Alice holds.

   In practice, Eve may already know the session ID (e.g., by sniffing it on an unencrypted HTTP connection, or via a cross-site scripting vulnerability, or because the exam tells her the ID directly). In that case, Eve simply uses it — no brute-force needed.

4. **Impersonation**: Eve sets her browser's `sid` cookie to the recovered value (`d6826fb6b31de8f6`) and requests `https://www.bob.example.com`. The server accepts it because it has no mechanism to detect that the session ID was replayed by a different party.

### Step 4: Why This Attack Succeeds

The attack succeeds because the session management scheme violates the principle that **session IDs must be unpredictable to anyone who does not possess the server-side session store**. Here, the session ID is derived solely from public information (username) and low-entropy information (a timestamp). There is:

- **No server-side session store** to validate additional context (e.g., IP address, User-Agent).
- **No server-side secret** mixed into the hash, which would prevent offline computation.
- **No binding** to the client (e.g., no HMAC signed by a server secret), so a valid session ID can be reused from any IP address.

The effective security strength of this session-ID scheme is at most **31 bits** (the width of the Unix timestamp), making it trivially brute-forceable on ordinary hardware in well under a second.

### Summary

Eve impersonates Alice by computing or observing the session ID. The root cause is that `create_session_id` uses only a low-entropy timestamp concatenated with the username — no secret — producing session IDs that are easily guessable. A correct implementation would use a cryptographically secure random number generator (e.g., `secrets.token_hex(32)`) to generate session IDs with sufficient entropy (≥128 bits) and bind sessions server-side with appropriate controls (e.g., binding to client attributes, short TTL, secure flags on cookies).
