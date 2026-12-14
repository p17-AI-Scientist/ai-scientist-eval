# Session State — Impersonation Attack

## Attack Explanation

Eve can impersonate Alice by **brute-forcing the session ID** and then injecting it as a `sid` cookie into her own requests to `https://www.bob.example.com`.

### Vulnerability 1: Predictable / low-entropy randomness

The "randomness" component of the session ID is:

```python
randomness = str(int(time.time()))
```

This is simply the Unix epoch timestamp in seconds, expressed as a decimal string. The timestamp is **fully predictable**: given a rough estimate of when Alice logged in (even within a window of days or weeks), Eve can enumerate every candidate timestamp and derive the corresponding session ID.

### Vulnerability 2: Deterministic hash of a known input

The session ID is computed as:

```
SID = SHA1(timestamp_string + username)[:16]
```

The username (`alice.muster@gmail.com`) is **known or easily guessable** (it is even provided in the scenario). The hash function `SHA1` is fully deterministic. Therefore, for every candidate timestamp Eve can precompute the candidate session ID:

```
candidate_sid = SHA1(str(candidate_timestamp) + "alice.muster@gmail.com").hexdigest()[:16]
```

### Vulnerability 3: Only 16 hex characters (4.7 bytes) of digest

The session ID is truncated to the first 16 hexadecimal characters of the SHA-1 digest. While 16 hex digits represents 64 bits, the *effective entropy* is negligible because the input to the hash (the timestamp) has very few possible values. Eve only needs to search the time window around when Alice logged in.

### Concrete Attack Steps

1. **Estimate the login time.** Eve observes or guesses that Alice logged in at approximately time $T_0$ (even a window of ±1 day is ample).
2. **Brute-force the timestamp.** For every integer timestamp $t$ in the window $[T_0 - \Delta, T_0 + \Delta]$, Eve computes:

   $$\text{candidate\_sid} = \text{SHA1}\big(\text{str}(t) \text{ concat } \text{"alice.muster@gmail.com"}\big).\text{hexdigest()}[:16]$$

3. **Check for a match.** If any candidate matches the known (or intercepted) session ID `d6826fb6b31de8f6`, Eve has found Alice's session.
4. **Inject the session cookie.** Eve sets the cookie `sid=<matching_sid>` in her browser and sends requests to `https://www.bob.example.com`. The server, which trusts the `sid` cookie as proof of identity, treats Eve as Alice.

### Feasibility

A brute-force over a 24-hour window (86,400 timestamps) requires 86,400 SHA-1 hash computations. On a modern laptop this takes **less than 0.03 seconds** (≈ 3.3 million hashes per second). Even a search window of weeks is trivial.

### Additional Contributing Factors (Defensive Flaws)

- **No server-side session store:** The server appears to derive (or validate) the session state from the cookie alone, meaning it offers no independent verification of the session ID.
- **Potential cookie flag weaknesses:** If the `sid` cookie is not set with `HttpOnly`, it is vulnerable to cross-site scripting (XSS) theft. If not set with `Secure`, it may be sent over unencrypted connections. Neither of these is required for the brute-force attack described above, but they compound the risk.

### Summary

The session ID scheme is **fundamentally broken** because:

1. The randomness source is a human-predictable value (the current time in seconds).
2. The username is known or easily guessable.
3. The session ID is short enough that an exhaustive search over the tiny valid input space is computationally trivial.

As a result, any attacker who can estimate *when* Alice logged in can **reproduce her session ID** and fully impersonate her without ever having access to her computer.
