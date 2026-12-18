# Answer to Question A: Session State

## Vulnerability Analysis

The session ID is generated as follows:

```python
randomness = str(int(time.time()))         # ← ~10 decimal digits, Unix timestamp
hash = hashlib.sha1((randomness + username)  # ← deterministic, public function
                    .encode("utf8"))
return hash.hexdigest()[:16]               # ← first 16 hex chars (64 bits)
```

Eve can impersonate Alice via a **brute-force attack on the timestamp** used as the sole source of "randomness."

---

## Step-by-Step Attack

**Step 1 — Eve learns the algorithm and Alice's username.**

The Python source code is presumably available to Eve (e.g., she is an attacker studying the target, or the code is open-source). The username `alice.muster@gmail.com` is either public (Alice's profile) or can be obtained via social engineering, a phishing page, or even from login error messages.

**Step 2 — Eve observes (or obtains) Alice's session ID.**

Eve does not need to intercept the cookie in transit (HTTPS prevents that). Instead, the session ID can be obtained by:

- Compromising a server-side log that records session IDs,
- Viewing a URL that still carries the SID as a query parameter (e.g., on the first request before a redirect),
- Social engineering (e.g., Eve pretends to be Alice and calls the helpdesk),
- Or any other side-channel that leaks the cookie value `d6826fb6b31de8f6`.

**Step 3 — Eve brute-forces the timestamp.**

Because `randomness = str(int(time.time()))`, the only secret is the Unix timestamp (in seconds) at the moment Alice logged in. This is a small, enumerable space.

For each candidate timestamp `t` in a plausible window, Eve computes:

```python
candidate = hashlib.sha1((str(t) + "alice.muster@gmail.com").encode("utf8")).hexdigest()[:16]
```

and checks whether `candidate == "d6826fb6b31de8f6"`.

**Computational cost:**

The SHA-1 hash function is extremely fast. On a modern CPU, Eve can compute approximately **2.5 million SHA-1 hashes per second**. The search space depends on how well Eve can estimate *when* Alice logged in:

| Estimation window | Candidates | Time at ~2.5M hashes/sec |
|---|---|---|
| ± 1 hour | 7,200 | < 5 ms |
| ± 1 day | 172,800 | < 70 ms |
| ± 1 week | 1,209,600 | < 0.5 s |
| ± 1 month | 25,920,000 | ~ 10 s |
| Any time in the past year | 31,536,000 | ~ 12 s |

Even if Eve has no idea of the approximate login time and must try every second over the past decade, the search space is at most ~315 million candidates, which takes on the order of **~2 minutes** on a modern laptop — entirely tractable.

**Step 4 — Eve sets the forged cookie.**

Once Eve finds the correct timestamp and thus the correct session ID `d6826fb6b31de8f6`, she sends it to `https://www.bob.example.com` as a `Cookie: sid=d6826fb6b31de8f6` header. The server accepts it, believing Eve is Alice.

---

## Root Cause

The fundamental flaw is that **the session ID generator uses only 32 bits of effective entropy** (the low-order 32 bits of a 10-digit Unix timestamp) instead of a cryptographically secure random number generator (e.g., `secrets.token_hex(16)`). The SHA-1 hash provides security against preimage attacks, but that is moot when the input space is so small that exhaustive search is trivial.

A correct implementation would use:

```python
import secrets
return secrets.token_hex(16)  # 32 random hex chars = 128 bits of entropy
```

This would give 128 bits of entropy (2¹²⁸ ≈ 3.4 × 10³⁸ possibilities), making brute-force computationally infeasible even with massive resources.

---

## Summary

| Element | Problem |
|---|---|
| **Randomness source** | `int(time.time())` — predictable, only seconds-level granularity |
| **Entropy** | ~32 effective bits (low 32 bits of a Unix timestamp), not 128+ bits |
| **Hash function** | SHA-1 is irrelevant — brute-forcing the tiny input space bypasses its security entirely |
| **Result** | Eve can reproduce the exact session ID by trying at most a few hundred million timestamps, then impersonate Alice |
