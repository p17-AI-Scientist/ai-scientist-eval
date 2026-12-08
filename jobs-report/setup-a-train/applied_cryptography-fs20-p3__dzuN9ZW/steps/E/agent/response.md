

### Question E

**Attack Description**
The vulnerability stems from the interaction between textbook RSA's multiplicative homomorphism and the server's fixed-position truncation. An attacker can trivially force the server to derive a known session key by manipulating the ciphertext.

1. **Intercept:** The attacker intercepts the target ciphertext $C^* = R^e \bmod N$ from the client.
2. **Choose Parameter:** The attacker selects $t = 1024$.
3. **Craft Ciphertext:** Using the multiplicative property of RSA encryption, the attacker computes a modified ciphertext:
   $$C_{\text{att}} = (2^t)^e \cdot C^* \bmod N = (2^{1024} R)^e \bmod N$$
   This is computed as $C_{\text{att}} \equiv 2^{et} C^* \pmod N$.
4. **Transmit:** The attacker sends $C_{\text{att}}$ to the server.

**Server Behavior & Key Recovery**
1. **Decryption:** The server decrypts $C_{\text{att}}$ to obtain $R_{\text{att}} = C_{\text{att}}^d \bmod N = 2^{1024} R \bmod N$.
2. **Size Analysis:** Since $R$ is a 1024-bit integer, $R < 2^{1024}$. Thus, $2^{1024} R < 2^{2048}$. Given that $N$ is a 3072-bit modulus ($N \ge 2^{3071}$), we have $2^{1024} R < N$. Consequently, the modulo operation does not change the value: $R_{\text{att}} = 2^{1024} R$.
3. **Truncation:** The server truncates $R_{\text{att}}$ to its least significant 1024 bits. Because $R_{\text{att}}$ is a multiple of $2^{1024}$, its binary representation consists of the bits of $R$ shifted left by 1024 positions, followed by exactly 1024 zeros. Therefore, the truncated value is deterministically $R' = 0^{1024}$.
4. **Key Derivation:** The server computes the session key $K = \text{SHA-256}(0^{1024})$. This is a publicly computable constant.
5. **Exploit:** The server then uses this $K$ to encrypt the fixed confirmation message and sends it to the attacker. The attacker, who precomputed $K_{\text{calc}} = \text{SHA-256}(0^{1024})$, uses it to decrypt the message. The attacker has successfully recovered the session key $K$ for this interaction.

**Efficiency Analysis**
- **Computational Cost:** The attacker performs one modular exponentiation to compute $(2^{1024})^e \bmod N$ (or simply a modular shift/reduction), one modular multiplication, and one constant-time hash computation. All operations are standard arithmetic with negligible overhead on modern hardware.
- **Time Complexity:** The exponentiation takes $O(\log e)$ time, which is effectively $O(1)$ for a fixed public exponent $e = 65537$. The overall attack runs in constant time.
- **Communication Cost:** Only one additional ciphertext (400 bytes) needs to be sent to the server.

**Practicality**
This attack is devastatingly practical and completely breaks the scheme:
1. **Universal Applicability:** The attack works for *any* session because the server's truncation logic is hardcoded and stateless. The attacker does not need to know the random value $R$, the private key $d$, or factor $N$.
2. **Trivial Execution:** It requires no cryptanalysis of the RSA trapdoor. The attacker merely exploits the algebraic structure of textbook RSA ($\text{Enc}(m_1 m_2) = \text{Enc}(m_1)\text{Enc}(m_2) \bmod N$) combined with a weak key derivation function that discards high-order bits.
3. **Total Confidentiality Break:** By forcing $R'$ to a known constant, the attacker reduces the key space to a single value. They can decrypt the server's confirmation message and, if they can also manipulate the client's perspective or intercept subsequent traffic encrypted under the forced key, they have full control over the session's confidentiality. This violates semantic security (IND-CPA) and demonstrates that textbook RSA with naive truncation padding provides zero security against chosen-ciphertext or manipulation attacks.