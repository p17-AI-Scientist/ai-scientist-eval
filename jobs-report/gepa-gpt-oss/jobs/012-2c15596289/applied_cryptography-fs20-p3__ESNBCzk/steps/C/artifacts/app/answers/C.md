# Problem 3 – Question C

**Why a deterministic encryption algorithm cannot achieve IND‑CCA security**

---

A public‑key encryption scheme \(\Pi = (\text{KGen},\text{Enc},\text{Dec})\) is called **deterministic** if, for a fixed public key \(\mathsf{pk}\) and a given plaintext \(m\), the ciphertext \(c = \text{Enc}(\mathsf{pk},m)\) is always the same; i.e., \(\text{Enc}\) contains no randomness or padding.

To be IND‑CCA secure, the scheme must resist the following adversarial game (see Question B).  In particular, after receiving a **challenge ciphertext** \(c^{*}=\text{Enc}(\mathsf{pk},m_{b})\) for a secret bit \(b\), the adversary may query a decryption oracle on *any* ciphertext *except* \(c^{*}\) (and any ciphertext that is trivially equivalent to it).  The adversary’s advantage must be negligible.

If \(\text{Enc}\) is deterministic, the adversary can break the game trivially:

1. **Chosen‑plaintext attack before the challenge** – The adversary can query the encryption algorithm itself (or simulate it, since the public key is known) on the two challenge messages \(m_{0}\) and \(m_{1}\).  Because encryption is deterministic, it obtains the exact ciphertexts
   \[ c_{0}=\text{Enc}(\mathsf{pk},m_{0}),\quad c_{1}=\text{Enc}(\mathsf{pk},m_{1}). \]
   These two ciphertexts are distinct (otherwise the scheme would be trivial and insecure) and one of them must be the challenger’s challenge ciphertext \(c^{*}\).

2. **Identifying the challenge ciphertext** – When the challenger sends the challenge ciphertext \(c^{*}\), the adversary simply compares it with \(c_{0}\) and \(c_{1}\).  If \(c^{*}=c_{0}\) the adversary outputs \(b'=0\); otherwise it outputs \(b'=1\).  This yields a perfect distinguishing advantage of 1, violating the IND‑CCA definition.

The same argument works even if the adversary is restricted from directly calling the encryption oracle during the pre‑challenge phase, because the public key is public and the encryption algorithm is deterministic and efficiently computable; the adversary can *locally* compute \(\text{Enc}(\mathsf{pk},m_{0})\) and \(\text{Enc}(\mathsf{pk},m_{1})\) without any interaction with the challenger.

Therefore a deterministic public‑key encryption scheme cannot hide which of two chosen messages was encrypted, even when the adversary is only given decryption‑oracle access.  Consequently, deterministic encryption fails the IND‑CCA security notion (and, in fact, already fails the weaker IND‑CPA notion). 

---

*In summary*: Determinism makes ciphertexts a deterministic function of the plaintext and public key, allowing an adversary to compute the exact ciphertexts of the challenge messages and recognise the challenge ciphertext exactly, giving the adversary a distinguishing advantage of 1.  Hence a deterministic PKE scheme cannot be IND‑CCA secure.