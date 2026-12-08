Let \(k\) be the security parameter and let  
\[
\Pi=(\mathsf{Gen},\mathsf{Enc},\mathsf{Dec})
\]
be an authenticated-encryption scheme. For randomized encryption, \(\mathsf{Enc}_K(m)\) samples fresh randomness internally; for nonce-based AE, the oracle below enforces the usual nonce uniqueness or the adversary supplies distinct nonces. \(\mathsf{Dec}_K(c)\) returns either a message \(m\) or the invalid symbol \(\bot\).

## IND-CPA security

The IND-CPA experiment gives the adversary a left-or-right encryption oracle.

```text
Experiment IND-CPA^b_\Pi(A):
    K <- Gen(1^k)
    b' <- A^{LR_K(\cdot,\cdot)}(1^k)
    return b'

Oracle LR_K(m0,m1):
    require |m0| = |m1|, and admissible nonces if nonce-based
    return Enc_K(m_b)
```

Here \(b\in\{0,1\}\). The adversary may make many left-or-right encryption queries, but is not given a decryption oracle. Its advantage is
\[
\mathsf{Adv}^{\mathrm{ind\text{-}cpa}}_\Pi(A)
=
\left|
\Pr[\mathrm{IND\text{-}CPA}^1_\Pi(A)=1]
-
\Pr[\mathrm{IND\text{-}CPA}^0_\Pi(A)=1]
\right|.
\]
Equivalently, if \(A\) outputs a guess \(b'\), this is
\[
2\left|\Pr[b'=b]-\frac12\right|.
\]

\(\Pi\) is IND-CPA-secure if for every probabilistic polynomial-time adversary \(A\),
\[
\mathsf{Adv}^{\mathrm{ind\text{-}cpa}}_\Pi(A)\le \mathsf{negl}(k).
\]
Concretely, \(\Pi\) is \((t,q_e,\mu,\varepsilon)\)-IND-CPA-secure if every adversary running in time at most \(t\), making at most \(q_e\) encryption/challenge queries whose total plaintext length is at most \(\mu\) bits, has
\[
\mathsf{Adv}^{\mathrm{ind\text{-}cpa}}_\Pi(A)\le \varepsilon.
\]

## INT-CTXT security

The INT-CTXT experiment gives the adversary encryption and decryption oracles. The adversary wins if it ever obtains a ciphertext that was not previously produced by the encryption oracle but that decrypts validly.

```text
Experiment INT-CTXT_\Pi(A):
    K <- Gen(1^k)
    S <- empty set
    win <- 0
    run A^{Enc_K(\cdot), Dec_K(\cdot)}(1^k)

Oracle Enc_K(m):
    c <- Enc_K(m)
    S <- S union {c}
    return c

Oracle Dec_K(c):
    m <- Dec_K(c)
    if m != ⊥ and c not in S:
        win <- 1
    return m

return win
```

Its advantage is
\[
\mathsf{Adv}^{\mathrm{int\text{-}ctxt}}_\Pi(A)
=
\Pr[\mathrm{INT\text{-}CTXT}_\Pi(A)=1].
\]
Equivalently, one may let \(A\) finally output a ciphertext \(c^*\), and define it to win if
\[
c^*\notin S
\quad\text{and}\quad
\mathsf{Dec}_K(c^*)\neq\bot.
\]
Some texts omit the decryption oracle from the INT-CTXT game; that only weakens the notion compared with the standard definition above.

\(\Pi\) is INT-CTXT-secure if for every probabilistic polynomial-time adversary \(A\),
\[
\mathsf{Adv}^{\mathrm{int\text{-}ctxt}}_\Pi(A)\le \mathsf{negl}(k).
\]
Concretely, \(\Pi\) is \((t,q_e,q_d,\mu,\varepsilon)\)-INT-CTXT-secure if every adversary running in time at most \(t\), making at most \(q_e\) encryption queries of total length at most \(\mu\) and at most \(q_d\) decryption queries, has
\[
\mathsf{Adv}^{\mathrm{int\text{-}ctxt}}_\Pi(A)\le \varepsilon.
\]

## AE security

An AE scheme \(\Pi\) is secure if it is both IND-CPA-secure and INT-CTXT-secure. That is, for every probabilistic polynomial-time adversary \(A\),
\[
\mathsf{Adv}^{\mathrm{ind\text{-}cpa}}_\Pi(A)\le \mathsf{negl}(k)
\quad\text{and}\quad
\mathsf{Adv}^{\mathrm{int\text{-}ctxt}}_\Pi(A)\le \mathsf{negl}(k).
\]
Concretely, for resource bounds \((t,q_e,q_d,\mu)\), \(\Pi\) is AE-secure with error \(\varepsilon\) if every adversary respecting those bounds has both advantages at most \(\varepsilon\). Security means that no feasible adversary can distinguish encryptions of chosen equal-length messages better than guessing, and no feasible adversary can produce a new ciphertext that decrypts validly, except with negligible probability.
