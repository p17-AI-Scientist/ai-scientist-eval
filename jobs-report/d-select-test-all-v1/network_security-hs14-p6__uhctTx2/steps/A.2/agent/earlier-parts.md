# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Network Security" exam.

# Topic: TLS (8 points)

# Question A: Key Exchange Mechanism Analysis

## Question A.1 (1 point)

Briefly explain the principle to achieve perfect forward secrecy (PFS) for TLS connections.

## How to submit

Write your complete answer to `/app/answers/A.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# TLS – Perfect Forward Secrecy (PFS)

**Principle**

Perfect forward secrecy (PFS) guarantees that the compromise of a long‑term private key (e.g., the server’s RSA/ECDSA signing key) does **not** allow an attacker to decrypt past TLS sessions that were recorded earlier.  In TLS this property is achieved by making the **session key** depend on **ephemeral, per‑connection key material** that is never stored and cannot be reconstructed from the server’s long‑term key.

The typical way to obtain PFS in TLS is to use an **ephemeral Diffie–Hellman** (DHE) or **ephemeral Elliptic‑Curve Diffie–Hellman** (ECDHE) key‑exchange, as defined in the TLS hand‑handshake:

1. **ClientHello** – the client advertises support for a DH‑based cipher suite (e.g., `TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384`).
2. **ServerHello + ServerKeyExchange** – the server generates a fresh DH/ECDH key pair `(g, y = g^b mod p)` (or the elliptic‑curve equivalent) **for this connection only** and signs the parameters with its long‑term signing key.  The signed parameters are sent to the client.
3. **ClientKeyExchange** – the client generates its own DH/ECDH key pair `(g, x)` and sends the public component `x` to the server.
4. Both parties compute the **shared secret** `K = (y)^x = (g^{b})^{x} = g^{bx}` (or the EC variant).  This secret is never transmitted and is discarded after the session ends.
5. From `K` a symmetric master secret is derived, which in turn yields the traffic‑encryption keys.

Because the DH/ECDH parameters are **ephemeral**:
- The server’s long‑term private key is only used to **authenticate** the exchange (sign the parameters), not to derive the session keys.
- Even if the long‑term private key is later exposed, an adversary cannot recompute the past shared secrets without the ephemeral private exponents `b` (server) or `x` (client), which were never stored.
- Consequently, any encrypted traffic captured during the session remains computationally infeasible to decrypt.

**Summary** – PFS in TLS is achieved by employing an ephemeral Diffie‑Hellman key‑exchange (DHE/ECDHE) whose per‑connection secret is signed with the server’s authentication key. The secrecy of past sessions is thus independent of the long‑term private key.   

---
*Answer written for the exam question A.1 (1 point).*
