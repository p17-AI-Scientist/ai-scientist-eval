# Problem 1 – Question C

**Definition of a nonce.**
A *nonce* (number used once) is a value that is required to be unique for each execution of a cryptographic operation.  Formally, a nonce \(N\) is drawn from a set \(\mathcal{N}\) such that for any two protocol runs (or two messages) the probability that the same \(N\) is reused is negligible (or zero, if the nonce is generated deterministically without repetition).  The uniqueness property may be achieved by:
- random sampling from a space large enough that collisions are negligible, or
- a deterministic counter that is never reset.
A nonce is **not** required to be secret; its main security role is to guarantee freshness and to prevent replay or duplication attacks.

**Why developers like nonce‑based schemes.**
1. **Simplicity of design.**  Many constructions become straightforward when a fresh value is available.  For example, a MAC can be built as \(\text{Tag}=F_K(M\,\|\,N)\) or an encryption scheme can use \(\text{CT}=E_K(M\,\|\,N)\) with a stream cipher or a block‑cipher mode that needs an IV.  Adding a nonce often turns an otherwise insecure deterministic primitive into a secure one without substantial algorithmic changes.
2. **Statelessness.**  A nonce can be generated locally (e.g., a counter) without keeping per‑session state on the server.  This reduces the need for database look‑ups or coordination, which is attractive for high‑throughput services.
3. **Replay protection.**  Because every legitimate message carries a unique nonce, a receiver can reject any message that contains a previously seen nonce.  Implementing such a check is usually easier than maintaining full message authentication histories.
4. **Compatibility with existing primitives.**  Most block‑cipher modes (CTR, GCM, CBC‑with‑random‑IV) and many MAC constructions (HMAC with a per‑message random key, CMAC with a pre‑pended nonce) are defined precisely for the case where a fresh, non‑repeating component is supplied.  Developers can thus reuse well‑studied libraries by simply supplying a nonce.
5. **Performance.**  Generating a nonce (especially a counter) is computationally cheap compared with generating a fresh cryptographic key for each operation.  This makes nonce‑based designs attractive when performance or latency is critical.

In summary, a nonce is a unique, typically public value that guarantees freshness.  Its use allows developers to obtain strong security properties (confidentiality, integrity, replay‑resistance) while keeping implementations simple, stateless, and efficient.
