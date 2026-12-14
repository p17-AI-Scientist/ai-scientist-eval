# Problem E – Attack on the “textbook‑RSA‑with‑hash” key‑transport scheme  

## 1.  Overview of the protocol  

* Client chooses a random 1024‑bit integer `R` and sends  

\[
C \;=\; R^{\,e}\pmod N ,
\qquad N\;(3072\text{ bits}),\; e = 2^{16}+1 .
\]

* Server decrypts with textbook RSA  

\[
R' \;=\; C^{\,d}\pmod N .
\]

  Because \(R<2^{1024}\ll N\), we have \(R'=R\).

* Server **truncates** \(R'\) to its **least‑significant 1024 bits** (which is exactly \(R\)) and derives the session key  

\[
K \;=\; \text{SHA‑256}(R) .
\]

* The server then uses \(K\) in an AE scheme to encrypt a *fixed* confirmation message that the client receives.  
  The attacker can observe this encrypted confirmation (or any other server output that depends on \(K\)).

The developer argues that the randomness of \(R\), the hash, the large modulus and the “non‑small’’ exponent protect the scheme.  
The claim is **false**: the multiplicative homomorphism of RSA together with the server’s truncation leaks the bits of \(R\) one by one.

--------------------------------------------------------------------

## 2.  Key observation: RSA is multiplicative  

For any integer \(x\) we have  

\[
\bigl( x^{e}\bmod N \bigr)\; \cdot\; \bigl( y^{e}\bmod N \bigr)
    \;\equiv\; (xy)^{e}\pmod N .
\]

Therefore, for a *fixed* ciphertext  

\[
C^{*}=R^{e}\pmod N ,
\]

and any integer \(t\ge 0\),

\[
C_{t}\;:=\;2^{e t}\,C^{*}\pmod N
        \;=\;(2^{t}R)^{e}\pmod N .
\]

When the server receives \(C_{t}\) it decrypts:

\[
R_{t}' \;=\; C_{t}^{\,d}\pmod N
        \;=\; 2^{t}R \pmod N .
\]

Because the modulus is 3072‑bit and \(R<2^{1024}\), we can choose any  
\(0\le t\le 2047\) and be **certain** that  

\[
2^{t}R < N .
\]

Hence for those \(t\) we obtain the *exact* integer  

\[
R_{t}' = 2^{t}R .
\]

The server then **truncates** the least‑significant 1024 bits of \(R_{t}'\) and hashes the result:

\[
K_{t}= \text{SHA‑256}\bigl(\operatorname{lsb}_{1024}(2^{t}R )\bigr).
\]

The attacker can see \(K_{t}\) (it is the key that encrypts the fixed
confirmation message).  Thus the attacker has an *oracle* that, on
input \(t\), returns the hash of the lower‑1024‑bit window of the
shifted value \(2^{t}R\).

--------------------------------------------------------------------

## 3.  Recovering the bits of \(R\) one by one  

Write  

\[
R = \sum_{i=0}^{1023} r_i \,2^{i},
\qquad r_i\in\{0,1\}.
\]

For a given shift \(t\) the binary representation of \(2^{t}R\) is

```
r_{1023} … r_{t} r_{t-1} … r_0 0 … 0
            ^--- lower 1024 bits start here ----^
```

The **least‑significant 1024 bits** of \(2^{t}R\) therefore consist of

* the bits \(r_{t-1},r_{t-2},\dots , r_{0}\) (i.e. the *t* least
  significant bits of the original \(R\)), **followed by** \(t\) zero
  bits.

Consequently, when the server hashes this 1024‑bit value we obtain

\[
K_t = \text{SHA‑256}\bigl( 0^{\,t}\,\Vert\, r_{t-1}r_{t-2}\dots r_{0}\bigr) .
\tag{1}
\]

Thus **the hash for shift \(t\) contains exactly the first \(t\) bits of
\(R\)** (padded on the left with zeros).  

### 3.1  Recovering the least‑significant bit  

Take \(t=1\).  Equation (1) becomes

\[
K_{1}= \text{SHA‑256}\bigl(0\,\Vert\, r_{0}\bigr) .
\]

The attacker can compute the two possible hashes  

\[
h_0=\text{SHA‑256}(0\Vert0),\qquad
h_1=\text{SHA‑256}(0\Vert1).
\]

Comparing with the observed \(K_1\) tells us whether \(r_0=0\) or
\(r_0=1\).

### 3.2  Recovering the next bit  

Now take \(t=2\).  Equation (1) is  

\[
K_{2}= \text{SHA‑256}\bigl(00\,\Vert\, r_{1}r_{0}\bigr).
\]

We already know \(r_{0}\) from the previous step, so we try the two
possibilities for \(r_{1}\) (concatenate the known \(r_{0}\)) and compare
the resulting hashes with \(K_{2}\).  The matching value reveals \(r_{1}\).

### 3.3  General step  

For any \(t\) ( \(1\le t\le 1024\) ) we already know the lower
\(t-1\) bits \(r_{t-2},\dots , r_{0}\).  
We try the two candidates for \(r_{t-1}\), compute the corresponding
hashes of the 1024‑bit string  

\[
0^{\,t}\,\Vert\, (r_{t-1}r_{t-2}\dots r_{0}),
\]

and compare with the observed \(K_t\).  Exactly one candidate matches,
giving us the next bit.

Repeating this procedure for \(t=1,2,\dots ,1024\) recovers **all 1024
bits of \(R\)**.

--------------------------------------------------------------------

## 4.  Obtaining the session key \(K\)

Once the attacker knows the complete \(R\), the session key is simply  

\[
K = \text{SHA‑256}(R),
\]

which the attacker can compute locally.  Hence the attacker learns the
exact key that the client and server will use for all subsequent
authenticated‑encryption messages.

--------------------------------------------------------------------

## 5.  Efficiency and practicality of the attack  

| Step | Cost |
|------|------|
| Compute the modified ciphertexts \(C_t = 2^{e t} C^{*}\bmod N\) for \(t=1\ldots 1024\). | 1024 modular exponentiations with *fixed* exponent \(e\) (fast) or, more simply, 1024 modular multiplications by the pre‑computed constant \(2^{e}\). |
| Send each \(C_t\) to the server and receive the server’s response (the AE‑encrypted confirmation). | 1024 network round‑trips – feasible on any modern network (a few seconds). |
| For each \(t\) test two candidate hashes. | 2·1024 = 2048 SHA‑256 evaluations – negligible CPU time. |
| Reconstruct \(R\) (bit‑by‑bit) and finally compute \(K\). | Linear in 1024 bits – trivial. |

Overall complexity is **\(O(1024)\) RSA‑modular operations and \(O(1024)\) hash
evaluations**, i.e. a few milliseconds of CPU work plus the network
latency of ≈ 1 kB of traffic.  No expensive lattice reduction, factoring,
or exhaustive search is required.  The attack works for *any* session
because the server always behaves identically: it decrypts the supplied
ciphertext, truncates to the low 1024 bits, hashes, and uses the hash as
the symmetric key.

--------------------------------------------------------------------

## 6.  Why the developer’s arguments do not help  

* **Random R** – randomness does not protect against an *oracle* that
  reveals a deterministic transformation (the hash) of a *function* of
  \(R\).

* **Avoiding small \(e\)** – the multiplicative property holds for **any**
  public exponent; using \(e=2^{16}+1\) only makes the computation of
  \(2^{e t}\) trivial, it does **not** block the attack.

* **Hashing** – the hash is applied *after* the truncation.  Truncation
  discards high‑order bits, turning the 1024‑bit secret into a
  low‑entropy value (only the unknown bits remain).  This makes the
  hash easily invertible by exhaustive search over the few remaining
  possibilities in each step.

* **Large modulus** – the modulus being 3072 bits merely guarantees that
  \(2^{t}R<N\) for all needed \(t\); it does *not* prevent the attacker
  from constructing the required ciphertext multiples.

--------------------------------------------------------------------

## 7.  Conclusion  

The protocol is **completely insecure**: an active attacker can recover
the entire 256‑bit session key with only 1024 adaptive queries to the
server.  The attack exploits the homomorphic property of RSA together
with the server’s deterministic truncation before hashing.  Because the
attack is linear‑time, requires only ordinary modular arithmetic and
hash evaluations, and needs no factorisation of \(N\), it is practical
in real‑world settings.  Consequently, the developer’s claim of security
is unfounded; a proper solution must use a *padding scheme* (e.g.
RSA‑OAEP or RSA‑KEM) that breaks the multiplicative structure and does
not reveal any deterministic function of the decrypted plaintext.
