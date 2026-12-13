# Problem 4D — Dangers of TLS EXPORT Cipher Suites

## 1. What Are EXPORT Cipher Suites?

EXPORT cipher suites were introduced in the mid-1990s due to U.S. government regulations that **prohibited the export** of strong cryptography from the United States. The export rules limited encryption strength to a maximum key length of **40 bits** (or equivalently, 512-bit RSA keys in some cases). To comply, software vendors created "export" variants of their products with severely weakened algorithms:

| EXPORT Cipher Suite                        | Key Length / Strength           |
|--------------------------------------------|---------------------------------|
| `TLS_RSA_EXPORT_WITH_RC4_40_MD5`           | 40-bit RC4, 40-bit RSA key      |
| `TLS_RSA_EXPORT_WITH_RC2_CBC_40_MD5`       | 40-bit RC2, 40-bit RSA key      |
| `TLS_RSA_EXPORT_WITH_DES40_CBC_SHA`        | 40-bit DES, 40-bit RSA key      |
| `TLS_DHE_EXPORT_WITH_DES40_CBC_SHA`        | 40-bit DES, 512-bit DHE prime   |
| `TLS_DHE_EXPORT_WITH_RC4_40_MD5`           | 40-bit RC4, 512-bit DHE prime   |

These cipher suites are **deliberately broken** by modern standards.

## 2. The Primary Danger: Cryptographic Weakness Enables Trivial Breakage

### (a) 40-bit symmetric encryption is trivially brute-forced

A 40-bit key space contains only 2⁴⁰ ≈ 1.1 × 10¹² possible keys. This can be exhaustively searched:

- **On modern hardware**, brute-forcing a 40-bit key takes **seconds to minutes**. With specialized hardware (ASICs, FPGAs, or even GPU clusters), it can be done in **milliseconds**.
- For comparison, AES-128 uses a 128-bit key, giving 2¹²⁸ ≈ 3.4 × 10³⁸ possibilities — brute-forcing this is physically infeasible even with all the computing power on Earth.

The difference is a factor of 2⁸⁸ ≈ 3 × 10²⁶ — astronomically large.

### (b) 512-bit RSA / DHE keys are broken by factoring or discrete log

Exports that rely on RSA or Diffie-Hellman with 512-bit keys expose the ephemeral or static RSA key to factorization:

- **512-bit RSA keys** can be factored in hours using the General Number Field Sieve (GNFS) on commodity hardware or in minutes on a small cluster. Factoring the server's RSA export key directly compromises server authentication *and* reveals the RSA-encrypted premaster secret.
- **512-bit DHE primes** are vulnerable to the **Logjam attack** (see below), which precomputes discrete logarithms for common 512-bit DH groups.

### (c) RC4 and 40-bit DES are broken by structural weaknesses

Even without brute-forcing, the algorithms themselves have known biases:

- **RC4** has well-documented statistical biases in its keystream that allow plaintext recovery from encrypted data without knowing the key. The RC4 vulnerability was demonstrated in 2013 (Barak et al., Alpar et al.) and led to RC4's deprecation in RFC 7465.
- **40-bit DES** uses DES with only 5 of the 8 key bytes set (3 out of 8 bytes forced to zero), further reducing the effective key space and making it trivially brute-forceable even beyond the 40-bit limit.

## 3. The Logjam Attack: A Specific Exploitation Against EXPORT

The **Logjam attack** (Aria Panario and Nick Sullivan, 2015; Tim Björklund et al., 2015) is a landmark exploit that specifically targets EXPORT-grade cipher suites and demonstrates why their continued support is catastrophic.

### How Logjam works

The attack exploits a common weakness in Diffie-Hellman key exchange: many implementations use the **same predefined prime** for their DHE groups, even for different connections. For 512-bit (EXPORT-grade) DH groups, these primes are well known and standardized.

An active man-in-the-middle can:

1. **Downgrade the connection** — The attacker intercepts the `ClientHello` and removes all strong cipher suites from the list, forcing the client and server to negotiate an EXPORT cipher suite (e.g., `TLS_DHE_EXPORT_WITH_DES40_CBC_SHA`).
2. **Precompute the discrete log** — The attacker precomputes the discrete logarithm for the common 512-bit DH prime. This computation is expensive (≈100 CPU-years on a 2015-era cluster, or hours on a $50k–$100k cloud GPU) but **is a one-time cost per prime**.
3. **Compute the shared secret in real time** — With the precomputed discrete log, the attacker can compute the Diffie-Hellman shared secret for any connection using that prime in **seconds**, deriving the session keys.
4. **Decrypt, read, and modify** the session data transparently.

The total cost to break a single TLS connection using Logjam on 512-bit DH is on the order of **a few hundred dollars** of cloud compute time (or near-zero for a 40-bit group). This makes the attack practical against anyone the attacker cares about.

### Why this is so dangerous

- The attack is **transparent**: the client and server believe they have established a secure channel.
- The attack enables **passive decryption of previously recorded traffic** if the attacker recorded the handshake and the DH public values (because they can later precompute and retroactively break the session).
- It breaks **forward secrecy**: although DHE provides forward secrecy in theory, the weak key size renders the key material instantly factorable/discrete-loggable.

## 4. Downgrade Attacks: The Role of EXPORT Suites in Exploiting Weakness

Beyond their inherent weaknesses, EXPORT cipher suites pose a **downgrade attack** threat even when they are not actively used:

### Mechanism of downgrade

If an EXPORT cipher suite appears anywhere in the client's `cipher_suites` list (even as the last entry), an active attacker performing a man-in-the-middle attack can:

1. Intercept the `ClientHello`.
2. Modify the `cipher_suites` list to **remove all strong cipher suites**, leaving only the EXPORT suites.
3. The server, seeing only EXPORT suites, selects the strongest one available.
4. Both sides establish a session with 40-bit or 512-bit security, thinking they are talking to each other directly.

This was demonstrated in 2015 by the Logjam researchers, who showed that **the mere presence of EXPORT cipher suites in the supported list is sufficient for downgrade**, even if the application never explicitly requests them.

### The fix: disabling EXPORT suites

The only safe mitigation is to **completely disable** all EXPORT cipher suites on both clients and servers. In practice, this is done by:

- **On servers:** Removing EXPORT suites from the configured list (e.g., setting `!EXPORT` in OpenSSL's cipher string, or using `SSL_OP_NO_SSLv2` / `SSL_OP_NO_TLSv1` to disable the versions that carried them).
- **On clients:** Modern browsers and TLS libraries disable EXPORT cipher suites by default, and some even ignore them in `ClientHello` if the server proposes them.

## 5. Summary of Dangers

| Danger                              | Explanation                                                                 |
|-------------------------------------|-----------------------------------------------------------------------------|
| Trivial brute-force of 40-bit keys  | 2⁴⁰ ≈ 10¹² keys; broken in seconds on modern hardware                       |
| Factoring of 512-bit RSA/DHE keys   | GNFS or discrete log precomputation breaks these in hours or minutes        |
| Algorithmic weaknesses (RC4, DES)   | RC4 has keystream biases; DES has short key length and known weaknesses     |
| Logjam downgrade attack             | Active attacker downgrades session to EXPORT and precomputed discrete logs break it cheaply |
| Downgrade via mere presence         | EXPORT suites need not be selected — their presence in the list is enough for a MITM to force them |
| Retroactive decryption              | Precomputed attacks allow later decryption of recorded sessions               |
| Violates forward secrecy            | Weak ephemeral keys are instantly recoverable, defeating the purpose of DHE |

## 6. Historical Note

EXPORT cipher suites have been **permanently disabled** in all major TLS implementations since the Logjam disclosure in 2015. RFC 7525 (2014) already deprecated them, and RFC 8996 (2021) officially deprecated TLS 1.2, further pushing the industry toward TLS 1.3, which **does not support any EXPORT cipher suites at all**. In TLS 1.3, the minimum key sizes are 256-bit for symmetric encryption and 256-bit for DH/ECDH groups, making the class of attacks that exploited EXPORT suites entirely infeasible.
