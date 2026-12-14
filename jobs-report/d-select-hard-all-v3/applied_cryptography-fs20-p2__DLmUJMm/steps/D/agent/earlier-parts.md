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

## Earlier part 3

## Question C (2 points)

The E&M option is not *generically secure*. Explain what is meant by *generic security* in this context, and demonstrate that E&M does not achieve it.

## How to submit

Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question C: Generic Security of E&M

### What is Generic Security?

Generic security in the context of authenticated encryption (AE) refers to the ability of a cryptographic scheme to maintain its security properties regardless of the specific details of the underlying primitives used. In other words, a generically secure AE scheme should be secure as long as the underlying encryption and MAC schemes are secure, without relying on any additional assumptions or properties specific to those schemes.

### Why E&M is Not Generically Secure

The E&M (Encrypt-and-MAC) construction, while providing both confidentiality and integrity, is not generically secure. This is due to several reasons:

1. ** Lack of Independence Between Encryption and Authentication**: In the E&M construction, the plaintext is both encrypted and authenticated in parallel. This lack of independence can lead to security vulnerabilities. For example, an adversary might be able to manipulate the ciphertext in a way that affects both the encryption and the MAC, potentially leading to successful attacks.

2. **Vulnerability to Certain Attacks**: The E&M construction may be vulnerable to certain types of attacks, such as the "slide" attack, where an adversary can exploit the parallel nature of the encryption and authentication processes to forge valid ciphertexts. This vulnerability arises because the encryption and authentication processes are not tightly coupled, allowing an adversary to manipulate the inputs to both processes independently.

3. **Dependence on Underlying Primitives**: The security of the E&M construction can depend on the specific properties of the underlying encryption and MAC schemes. For instance, if the encryption scheme is not secure against chosen plaintext attacks (IND-CPA), or if the MAC scheme is not secure against existential forgery (INT-CTXT), the overall security of the E&M construction may be compromised. This dependence on the specific properties of the underlying primitives means that the E&M construction is not generically secure.

### Conclusion

While the E&M construction provides a straightforward way to achieve authenticated encryption, it is not generically secure due to its lack of independence between encryption and authentication, vulnerability to certain attacks, and dependence on the specific properties of the underlying primitives. As a result, other constructions such as Encrypt-then-MAC (EtM) are often preferred for their stronger security guarantees.
