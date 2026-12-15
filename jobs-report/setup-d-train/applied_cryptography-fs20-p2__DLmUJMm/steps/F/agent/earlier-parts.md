# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 5

## Question E (5 points)

Show by means of an example involving CBC-mode encryption and CBC-MAC that the EtM construction can fail to provide AE security if the same key is used in both the symmetric encryption and MAC scheme components. You may consider a restricted message space in your scheme, but you must state clearly what message space your EtM example supports. You should show that your EtM example fails to achieve both confidentiality and integrity, giving details of attacks and adversarial advantages against both notions for your specific EtM example. You do *not* need to establish the security of the symmetric encryption and MAC scheme components, but they should meet appropriate security notions.

## How to submit

Write your complete answer to `/app/answers/E.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 5

# Problem 2: Authenticated Encryption (AE) and Generic Composition

## Question E: EtM Construction Failure with Shared Key

### Message Space

We consider a restricted message space consisting of single-block messages. This means that each message is exactly one block in length, and we denote the message space as $\\mathcal{M} = \\{0,1\\^n\\}$ where $n$ is the block size.

### Construction Details

We use CBC-mode encryption and CBC-MAC with the same key $k$ for both operations. The construction is as follows:

1. **Encryption**: Given a plaintext $m \\in \\mathcal{M}$:
   - Compute the ciphertext $c = \\text{Enc}_{k}(m)$ using CBC-mode encryption with a random initialization vector (IV).
   - Compute the MAC tag $t = \\text{MAC}_{k}(c)$ using CBC-MAC.
   - The authenticated ciphertext is $(c, t)$.

2. **Decryption**: Given an authenticated ciphertext $(c, t)$:
   - Verify the MAC tag $t$ using $\\text{Verify}_{k}(c, t)$. If the verification fails, output $\\bot$.
   - If the verification succeeds, decrypt the ciphertext $c$ using $\\text{Dec}_{k}(c)$ to obtain the plaintext $m$.

### Attacks and Adversarial Advantages

#### Confidentiality Attack

An adversary can exploit the shared key to break the confidentiality of the EtM construction. Here's how:

1. The adversary chooses two plaintexts $m_0$ and $m_1$ of equal length.
2. The adversary obtains the authenticated ciphertext $(c, t)$ for one of these plaintexts.
3. The adversary computes the MAC of the ciphertext $c$ using the same key $k$: $t' = \\text{MAC}_{k}(c)$.
4. Since the key $k$ is the same for both encryption and MAC, the adversary can verify if $t' = t$. If they are equal, the adversary can conclude that the ciphertext $c$ corresponds to $m_0$; otherwise, it corresponds to $m_1$.

The adversary's advantage in this game is:

$$\\text{Adv}_{\\mathcal{A}}^{\\text{IND-CPA}}(\\text{EtM}) = 1$$

This shows that the EtM construction fails to provide IND-CPA security when the same key is used for both encryption and MAC.

#### Integrity Attack

An adversary can also exploit the shared key to break the integrity of the EtM construction. Here's how:

1. The adversary obtains an authenticated ciphertext $(c, t)$.
2. The adversary chooses a different plaintext $m'$ and computes its ciphertext $c' = \\text{Enc}_{k}(m')$.
3. The adversary computes the MAC of the new ciphertext $c'$ using the same key $k$: $t' = \\text{MAC}_{k}(c')$.
4. The adversary replaces the original authenticated ciphertext $(c, t)$ with the new one $(c', t')$.

Since the key $k$ is the same for both encryption and MAC, the new authenticated ciphertext $(c', t')$ will be accepted as valid. This shows that the EtM construction fails to provide INT-CTXT security when the same key is used for both encryption and MAC.

### Conclusion

The EtM construction fails to provide AE security when the same key is used for both encryption and MAC. This is demonstrated by the attacks described above, which exploit the shared key to break both confidentiality and integrity. Therefore, it is crucial to use separate keys for encryption and MAC in the EtM construction to ensure AE security.
