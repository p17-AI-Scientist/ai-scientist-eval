# Question B – Composition of Encryption and MAC

We are given a symmetric encryption scheme \(\mathcal{E}= (\mathsf{KGen}_E, \mathsf{Enc}, \mathsf{Dec})\) and a MAC scheme \(\mathcal{M}= (\mathsf{KGen}_M, \mathsf{Tag}, \mathsf{Vfy})\).  Both are assumed to be *key‑separate*: each algorithm receives its own secret key.  In practice the two keys may be derived from a master key, but for clarity we denote them \(k_E\) and \(k_M\) respectively.

The goal is to obtain an **authenticated‑encryption (AE)** primitive \(\Pi = (\mathsf{KeyGen}, \mathsf{Enc}^*, \mathsf{Dec}^*)\) that provides confidentiality (IND‑CPA) and integrity (INT‑CTXT).  Three generic ways of composing \(\mathcal{E}\) and \(\mathcal{M}\) are commonly studied:

* **Encrypt‑then‑MAC (EtM)**
* **MAC‑then‑Encrypt (MtE)**
* **Encrypt‑and‑MAC (E\&M)**

Below we give the precise algorithms for each construction, discuss key generation, and indicate why the construction is intended to achieve AE security.

---

## 1. Encrypt‑then‑MAC (EtM)

### Key generation
```
(k_E, k_M) ← (KGen_E(), KGen_M())
```
The two keys are independent (or independently derived from a master key).

### Encryption \(\mathsf{Enc}^{\text{EtM}}\)
Input: key pair \((k_E,k_M)\), plaintext \(m\).
1. Compute the ciphertext of the plaintext:
   \[c \gets \mathsf{Enc}_{k_E}(m).\]
2. Compute a MAC **over the ciphertext** (including any nonce/IV that is part of \(c\)):
   \[t \gets \mathsf{Tag}_{k_M}(c).\]
3. Output the authenticated ciphertext pair:
   \[\text{CT} \gets (c, t).\]

### Decryption \(\mathsf{Dec}^{\text{EtM}}\)
Input: key pair \((k_E,k_M)\), authenticated ciphertext \((c,t)\).
1. Verify the MAC first:
   \[\text{accept} \gets \mathsf{Vfy}_{k_M}(c, t).\]
   If verification fails, output \(\bot\) (reject).
2. If the MAC is valid, decrypt the ciphertext:
   \[m \gets \mathsf{Dec}_{k_E}(c).\]
3. Return \(m\).

### Rationale
The MAC is computed **after** encryption, so any modification of the ciphertext is detected before decryption.  If the MAC scheme is strongly unforgeable and the encryption scheme is IND‑CPA secure, the composition achieves IND‑CPA + INT‑CTXT security.  This is the construction most often proven secure in the literature.

---

## 2. MAC‑then‑Encrypt (MtE)

### Key generation
```
(k_E, k_M) ← (KGen_E(), KGen_M())
```

### Encryption \(\mathsf{Enc}^{\text{MtE}}\)
Input: \((k_E,k_M)\), plaintext \(m\).
1. Compute a MAC on the *plaintext*:
   \[t \gets \mathsf{Tag}_{k_M}(m).\]
2. Append the tag to the message (or encode as a tuple) and encrypt the whole package:
   \[c \gets \mathsf{Enc}_{k_E}(m \| t).\]
3. Output the ciphertext \(c\).

### Decryption \(\mathsf{Dec}^{\text{MtE}}\)
Input: \((k_E,k_M)\), ciphertext \(c\).
1. Decrypt first:
   \[m' \| t' \gets \mathsf{Dec}_{k_E}(c).\]
   If decryption returns \(\bot\), output \(\bot\).
2. Verify the extracted tag:
   \[\text{accept} \gets \mathsf{Vfy}_{k_M}(m', t').\]
   If verification fails, output \(\bot\).
3. Return the plaintext \(m'\).

### Rationale
The MAC is computed on the *plaintext* and then hidden inside the ciphertext.  This construction can be insecure if the encryption scheme is not **ciphertext‑integrity** preserving (e.g., if it is malleable).  An active adversary might manipulate the ciphertext, cause a predictable change in the decrypted plaintext, and thereby influence the tag verification outcome.  The classic counter‑example is encrypt‑then‑MAC's superiority; MtE is only secure when the encryption scheme provides strong integrity (e.g., is itself an authenticated encryption scheme) or when the MAC is a deterministic, collision‑resistant function that survives decryption‑induced changes.

---

## 3. Encrypt‑and‑MAC (E\&M)

### Key generation
```
(k_E, k_M) ← (KGen_E(), KGen_M())
```

### Encryption \(\mathsf{Enc}^{\text{E\&M}}\)
Input: \((k_E,k_M)\), plaintext \(m\).
1. Encrypt the plaintext:
   \[c \gets \mathsf{Enc}_{k_E}(m).\]
2. Compute a MAC **over the original plaintext** (or over both plaintext and ciphertext; the usual variant uses the plaintext):
   \[t \gets \mathsf{Tag}_{k_M}(m).\]
3. Output the pair \((c, t)\).

### Decryption \(\mathsf{Dec}^{\text{E\&M}}\)
Input: \((k_E,k_M)\), pair \((c, t)\).
1. Decrypt the ciphertext:
   \[m \gets \mathsf{Dec}_{k_E}(c).\]
   If decryption fails, output \(\bot\).
2. Verify the MAC on the recovered plaintext:
   \[\text{accept} \gets \mathsf{Vfy}_{k_M}(m, t).\]
   If verification fails, output \(\bot\).
3. Return \(m\).

### Rationale
Both the ciphertext and a tag on the *plaintext* are transmitted independently.  An adversary could replace the ciphertext with a different one while keeping the original tag; the decryption would succeed but the tag verification would fail, leading to rejection.  However, if the encryption scheme is **malleable**, the attacker may be able to craft a new ciphertext whose decryption produces a related plaintext for which the original tag still verifies (e.g., with a linear MAC).  Consequently, E\&M is generally regarded as the weakest composition; it is only safe when the MAC is a **strongly unforgeable** MAC on the plaintext *and* the encryption scheme is non‑malleable, which is a stronger requirement than for EtM.

---

## 4. Summary comparison
| Construction | Order of operations | Verification point | Typical security guarantee |
|--------------|--------------------|--------------------|----------------------------|
| **Encrypt‑then‑MAC (EtM)** | Encrypt → MAC over ciphertext | Verify MAC *before* decryption | Proven secure when \(\mathcal{E}\) is IND‑CPA and \(\mathcal{M}\) is SUF‑MAC; yields IND‑CPA + INT‑CTXT |
| **MAC‑then‑Encrypt (MtE)** | MAC over plaintext → encrypt (plaintext‖tag) | Verify MAC *after* decryption | Secure only if \(\mathcal{E}\) provides ciphertext integrity (e.g., is already an AE) |
| **Encrypt‑and‑MAC (E\&M)** | Encrypt plaintext **and** MAC plaintext independently | Verify MAC *after* decryption | Generally insecure unless both primitives are strong and non‑malleable; not recommended |

The exam answer therefore describes each construction precisely, lists the key generation, encryption and decryption algorithms, and explains the intended security rationale.
