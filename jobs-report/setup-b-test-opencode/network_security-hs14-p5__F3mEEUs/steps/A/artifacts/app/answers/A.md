# Answer to Question A: Session State

## Vulnerability Analysis

Eve can impersonate Alice by **brute-forcing the session ID** (`sid` cookie). The session ID generation scheme is critically weak, and the attack proceeds as follows.

---

## Step-by-step Attack

### What Eve Knows

1. **The session cookie name** is `sid` (this is a standard convention and is visible in server responses or the application code if open-source).
2. **The target session ID** is `d6826fb6b31de8f6` (Eve observes this, e.g., via a network sniffing attack on an unencrypted connection, or by simply trying any session ID and learning that `d6826fb6b31de8f6` is the one associated with Alice).
3. **Alice's username** is `alice.muster@gmail.com` (this is typically visible — e.g., on a "Welcome back, alice.muster@gmail.com" page, in error messages, or from a social-engineering standpoint).
4. **The algorithm** for session ID generation is known (or can be reverse-engineered from the application).

### What Eve Must Guess

The session ID is computed as:

```
randomness = str(int(time.time()))        # current Unix timestamp in seconds
hash       = SHA1(randomness + username)
session_id = hexdigest(hash)[:16]
```

The only unknown is the **timestamp** (`randomness`) at which Alice logged in. All other inputs — the username and the algorithm — are known to Eve.

### The Brute-Force Attack

Because `randomness` is simply the current time in **seconds since the Unix epoch**, the search space is tiny:

- **Per hour:** 3,600 possible values
- **Per day:** 86,400 possible values
- **Per year:** ~31,536,000 possible values

SHA1 is extremely fast — modern CPUs can compute hundreds of thousands to millions of SHA1 hashes per second. Eve can iterate over all possible timestamps within a reasonable window, compute the hash, take the first 16 hex digits, and compare against `d6826fb6b31de8f6`.

Even if Eve does not know when Alice logged in precisely, she can still brute-force over a large window (e.g., a year's worth of timestamps). The entire search of one year's worth of timestamps involves only ~31.5 million SHA1 computations, which takes on the order of **seconds to a minute** on a modern CPU.

### Example Pseudocode of Eve's Attack

```python
import hashlib

target = "d6826fb6b31de8f6"
username = "alice.muster@gmail.com"

# Brute-force over all possible timestamps within a 1-year window
for epoch in range(start_epoch, end_epoch):
    randomness = str(int(epoch))
    h = hashlib.sha1((randomness + username).encode("utf8"))
    candidate = h.hexdigest()[:16]
    if candidate == target:
        print(f"Found session ID! Timestamp was {time.ctime(epoch)}")
        # Eve now knows the valid session ID and can submit it as the `sid` cookie
        break
```

### How Eve Uses the Found Session ID

Once Eve finds a timestamp that produces the session ID `d6826fb6b31de8f6`, she sets the `sid` cookie to that value in her own browser and navigates to `https://www.bob.example.com`. The server will validate the session ID, find it valid, and treat Eve as Alice.

---

## Root Cause: Insufficient Entropy in the Session ID

The session ID derivation has a fundamental design flaw:

1. **Predictable randomness:** The function claims to use `time.time()` as a source of randomness, but wall-clock time is **not random** — it is sequential, publicly observable, and trivially guessable within a small window. This is not cryptographically secure randomness.

2. **Deterministic function:** SHA1 is a deterministic hash function. Given the same inputs, it always produces the same output. There is no secret key, no server-side state lookup, and no non-deterministic element.

3. **Short session ID:** The session ID is truncated to 16 hex characters (64 bits). Even if the hash had more entropy, truncating it further reduces the search space. However, the **dominant** weakness is the predictable timestamp input, not the truncation.

4. **No server-side session store:** The design appears to derive the session ID entirely client-side from known information. There is no server-side session table that maps session IDs to user identities. An attacker who can compute a valid session ID is equivalent to having the server issue one.

---

## Mitigations

To prevent this attack, the session ID generation should:

1. **Use a cryptographically secure random number generator** (e.g., `secrets.token_hex(32)` in Python 3) to generate at least 128 bits of entropy, completely independent of timestamps.
2. **Maintain a server-side session store** that maps session IDs to user data, with proper session binding (e.g., to IP address or user agent as a secondary check, though this is not a primary defense).
3. **Use a keyed hash (HMAC)** with a server-side secret if the session ID must include user-specific information.

In short, **time is not randomness**, and session IDs that are derived from predictable inputs are trivially forgeable.
