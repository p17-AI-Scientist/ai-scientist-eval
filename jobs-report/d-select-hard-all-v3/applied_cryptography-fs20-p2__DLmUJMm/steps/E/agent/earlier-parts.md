# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 2 (25 points)

## Problem context

This question concerns Authenticated Encryption (AE) and the use of generic composition to achieve it.

## Question A (4 points)

Security for AE schemes is defined in terms of the combination of two security notions: indistinguishability under chosen plaintext attacks (IND-CPA security) and integrity of ciphertexts (INT-CTXT security). Give definitions of these two security notions, using diagrams to illustrate your answer if you wish. In each case, define the adversary’s advantage, and state what it means for an AE scheme to be secure in terms of the resources consumed by the adversary.

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question A: Definitions of IND-CPA and INT-CTXT Security

### Indistinguishability under Chosen Plaintext Attacks (IND-CPA) Security

IND-CPA security ensures that an adversary cannot distinguish between the encryptions of two different plaintexts of their choice. The security notion is defined using the following experiment:

1. The adversary $\mathcal{A}$ chooses two plaintexts $m_0$ and $m_1$ of equal length.
2. A random bit $b \in \{0,1\}$ is chosen, and the adversary receives the encryption of $m_b$ under the key $k$.
3. The adversary outputs a bit $b'$, and wins if $b' = b$.

The adversary's advantage is defined as:

$$\text{Adv}_{\mathcal{A}}^{\text{IND-CPA}}(\mathcal{E}) = |\text{Pr}[b' = b] - \frac{1}{2}|$

An AE scheme is considered IND-CPA secure if no efficient adversary can achieve a non-negligible advantage in this game.

### Integrity of Ciphertexts (INT-CTXT) Security

INT-CTXT security ensures that an adversary cannot generate a valid ciphertext for a plaintext of their choice. The security notion is defined using the following experiment:

1. The adversary $\mathcal{A}$ is given access to an encryption oracle under the key $k$.
2. The adversary generates a ciphertext $c^*$ and wins if it is accepted as valid and decrypts to a plaintext $m^*$ that was not queried to the encryption oracle.

The adversary's advantage is defined as the probability that the adversary wins the game:

$$\text{Adv}_{\mathcal{A}}^{\text{INT-CTXT}}(\mathcal{E}) = \text{Pr}[\text{Adversary wins}]$

An AE scheme is considered INT-CTXT secure if no efficient adversary can achieve a non-negligible advantage in this game.

## Resources Consumed by the Adversary

For an AE scheme to be secure, the resources consumed by the adversary (e.g., time, computational power) must be significant enough that the scheme remains secure in practice. This means that the adversary should not be able to break the security of the scheme with feasible resources, ensuring the practical security of the AE scheme.

## Earlier part 2

## Question B (6 points)

One way to build an AE scheme is to compose a symmetric encryption scheme and a MAC scheme. There are three options for doing so: EtM, MtE and E&M. Given a symmetric encryption scheme with algorithms (KGen$_E$, Enc, Dec) and a MAC scheme with algorithms (KGen$_M$, Tag, Vfy), describe each of these options.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question B: Composition of Symmetric Encryption and MAC Schemes

There are three main options for composing a symmetric encryption scheme and a MAC scheme to achieve authenticated encryption (AE): Encrypt-then-MAC (EtM), MAC-then-Encrypt (MtE), and Encrypt-and-MAC (E&M). Below, we describe each of these options in detail.

### 1. Encrypt-then-MAC (EtM)

In the EtM construction, the plaintext is first encrypted using the symmetric encryption scheme, and then the ciphertext is authenticated using the MAC scheme. The algorithms for this construction are as follows:

1. **Key Generation (KGen):**
   - Generate a key $k_E$ for the encryption scheme using $KGen_E$.
   - Generate a key $k_M$ for the MAC scheme using $KGen_M$.
   - The AE key is $(k_E, k_M)$.

2. **Encryption (Enc):**
   - Given a plaintext $m$, compute the ciphertext $c = Enc_{k_E}(m)$.
   - Compute the MAC tag $t = Tag_{k_M}(c)$.
   - The authenticated ciphertext is $(c, t)$.

3. **Decryption (Dec):**
   - Given an authenticated ciphertext $(c, t)$, verify the MAC tag using $Vfy_{k_M}(c, t)$. If the verification fails, output $\bot$.
   - If the verification succeeds, decrypt the ciphertext using $Dec_{k_E}(c)$ to obtain the plaintext $m$.

The EtM construction ensures that the ciphertext is authenticated, providing both confidentiality and integrity. It is generally considered secure against various attacks, including those that exploit the interaction between encryption and authentication.

### 2. MAC-then-Encrypt (MtE)

In the MtE construction, the plaintext is first authenticated using the MAC scheme, and then the resulting tag and plaintext are encrypted together. The algorithms for this construction are as follows:

1. **Key Generation (KGen):**
   - Generate a key $k_E$ for the encryption scheme using $KGen_E$.
   - Generate a key $k_M$ for the MAC scheme using $KGen_M$.
   - The AE key is $(k_E, k_M)$.

2. **Encryption (Enc):**
   - Given a plaintext $m$, compute the MAC tag $t = Tag_{k_M}(m)$.
   - Encrypt the concatenation of the plaintext and the tag, $c = Enc_{k_E}(m \| t)$.
   - The authenticated ciphertext is $c$.

3. **Decryption (Dec):**
   - Given a ciphertext $c$, decrypt it using $Dec_{k_E}(c)$ to obtain $(m, t)$.
   - Verify the MAC tag using $Vfy_{k_M}(m, t)$. If the verification fails, output $\bot$.
   - If the verification succeeds, output the plaintext $m$.

The MtE construction ensures that the plaintext is authenticated before encryption. However, it may be vulnerable to certain attacks if the encryption scheme does not provide sufficient integrity protection.

### 3. Encrypt-and-MAC (E&M)

In the E&M construction, the plaintext is encrypted and authenticated in parallel. The algorithms for this construction are as follows:

1. **Key Generation (KGen):**
   - Generate a key $k_E$ for the encryption scheme using $KGen_E$.
   - Generate a key $k_M$ for the MAC scheme using $KGen_M$.
   - The AE key is $(k_E, k_M)$.

2. **Encryption (Enc):**
   - Given a plaintext $m$, compute the ciphertext $c = Enc_{k_E}(m)$.
   - Compute the MAC tag $t = Tag_{k_M}(m)$.
   - The authenticated ciphertext is $(c, t)$.

3. **Decryption (Dec):**
   - Given an authenticated ciphertext $(c, t)$, verify the MAC tag using $Vfy_{k_M}(m, t)$. If the verification fails, output $\bot$.
   - If the verification succeeds, decrypt the ciphertext using $Dec_{k_E}(c)$ to obtain the plaintext $m$.

The E&M construction provides both confidentiality and integrity. However, it may be vulnerable to certain attacks if the encryption and authentication schemes are not carefully chosen or if the implementation is not secure.

### Summary

- **EtM (Encrypt-then-MAC):** Encrypts the plaintext first, then authenticates the ciphertext. Generally secure against various attacks.
- **MtE (MAC-then-Encrypt):** Authenticates the plaintext first, then encrypts the plaintext and tag. May be vulnerable to certain attacks if the encryption scheme does not provide sufficient integrity protection.
- **E&M (Encrypt-and-MAC):** Encrypts and authenticates the plaintext in parallel. Provides both confidentiality and integrity but may be vulnerable to certain attacks if not implemented securely.

Each of these constructions has its own advantages and potential vulnerabilities, and the choice between them depends on the specific security requirements and the properties of the underlying encryption and MAC schemes.

## Earlier part 4

## Question D (6 points)

Give a sketch proof that the EtM construction is generically secure as an AE scheme. State carefully any security assumptions that you make about the component schemes.

## How to submit

Write your complete answer to `/app/answers/D.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question D: Sketch Proof of EtM Construction's Generic Security

### Security Assumptions

We make the following security assumptions about the component schemes:

1. **Symmetric Encryption Scheme (Enc, Dec)**: We assume that the symmetric encryption scheme is secure under indistinguishability under chosen plaintext attacks (IND-CPA). This means that an adversary cannot distinguish between the encryptions of two different plaintexts of its choice.

2. **MAC Scheme (Tag, Vfy)**: We assume that the MAC scheme is secure under integrity of ciphertext attacks (INT-CTXT). This means that an adversary cannot generate a valid MAC tag for a ciphertext it hasn't seen before.

### Sketch Proof of EtM Construction's Generic Security

The EtM (Encrypt-then-MAC) construction involves the following steps:

1. **Encryption**: Given a plaintext \[ m \], compute the ciphertext \[ c = \text{Enc}_{k_E}(m) \].
2. **MAC Generation**: Compute the MAC tag \[ t = \text{Tag}_{k_M}(c) \].
3. **Authenticated Ciphertext**: The authenticated ciphertext is \[ (c, t) \].

We need to show that the EtM construction is generically secure as an AE scheme, meaning it provides both IND-CPA and INT-CTXT security under the given assumptions.

#### IND-CPA Security

To prove that the EtM construction is IND-CPA secure, consider an adversary \[ \mathcal{A} \] that attempts to distinguish between the encryptions of two plaintexts \[ m_0 \] and \[ m_1 \]. The adversary's advantage in this game is defined as:

\[
\text{Adv}_{\mathcal{A}}^{\text{IND-CPA}}\left(\text{EtM}\right) = \left|\text{Pr}\left[b' = b\right] - \frac{1}{2}\right|\n\]

where \[ b \] is the random bit chosen to encrypt \[ m_b \], and \[ b' \] is the adversary's guess.

**Proof Sketch**\n\n1. **Indistinguishability of Ciphertexts**: Since the encryption scheme is IND-CPA secure, the ciphertext \[ c \] reveals no information about the plaintext \[ m \]. Therefore, the adversary cannot distinguish between the ciphertexts of \[ m_0 \] and \[ m_1 \] based on \[ c \].

2. **MAC Independence**: The MAC is applied after encryption, so it does not affect the indistinguishability property. The MAC tag \[ t \] is computed on the ciphertext \[ c \], and since \[ c \] is indistinguishable, \[ t \] also does not reveal any information about the plaintext.

3. **Combined Security**: The combination of the IND-CPA secure encryption scheme and the MAC scheme ensures that the authenticated ciphertext \[ (c, t) \] is also indistinguishable. Therefore, the adversary cannot achieve a non-negligible advantage in the IND-CPA game.

Thus, the EtM construction is IND-CPA secure under the assumption that the underlying encryption scheme is IND-CPA secure.

#### INT-CTXT Security

To prove that the EtM construction is INT-CTXT secure, consider an adversary \[ \mathcal{A} \] that attempts to generate a valid authenticated ciphertext \[ (c^\*, t^\*) \] for a plaintext \[ m^\* \] it hasn't seen before. The adversary's advantage in this game is defined as the probability that it wins the game:

\[
\text{Adv}_{\mathcal{A}}^{\text{INT-CTXT}}\left(\text{EtM}\right) = \text{Pr}\left[\text{Adversary wins}\right]\n\]

**Proof Sketch**\n\n1. **Integrity of Ciphertexts**: Since the MAC scheme is INT-CTXT secure, the adversary cannot generate a valid MAC tag \[ t^\* \] for a ciphertext \[ c^\* \] it hasn't seen before. This means that any attempt to forge an authenticated ciphertext will result in an invalid MAC tag.

2. **Encryption Independence**: The encryption scheme ensures that the ciphertext \[ c \] is a secure encryption of the plaintext \[ m \]. Even if the adversary modifies the ciphertext, the MAC verification will fail during decryption because the MAC tag \[ t \] is computed on the original ciphertext \[ c \].

3. **Combined Security**: The combination of the INT-CTXT secure MAC scheme and the encryption scheme ensures that the authenticated ciphertext \[ (c, t) \] is also secure against integrity attacks. Therefore, the adversary cannot achieve a non-negligible advantage in the INT-CTXT game.

Thus, the EtM construction is INT-CTXT secure under the assumption that the underlying MAC scheme is INT-CTXT secure.

### Conclusion

The EtM construction is generically secure as an AE scheme under the security assumptions that the underlying symmetric encryption scheme is IND-CPA secure and the MAC scheme is INT-CTXT secure. This means that the EtM construction provides both confidentiality and integrity guarantees, making it a secure choice for authenticated encryption.
