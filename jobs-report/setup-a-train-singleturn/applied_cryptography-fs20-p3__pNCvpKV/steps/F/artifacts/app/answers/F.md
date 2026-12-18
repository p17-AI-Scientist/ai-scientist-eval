To modify the developer's protocol in a minimally invasive way while ensuring security, we can incorporate a well-established padding scheme such as Optimal Asymmetric Encryption Padding (OAEP). Here's how to do it:

1. **Use OAEP Padding**: Instead of directly encrypting the random value \( R \), the client should first apply OAEP padding to \( R \) before performing the RSA encryption. OAEP is designed to ensure that the encryption process is probabilistic and semantically secure, even when using deterministic encryption schemes like RSA.

2. **Encryption Process**:
   - The client selects \( R \) uniformly at random from \(\{0, 1\}^{1024}\).
   - The client applies OAEP padding to \( R \) to produce a padded message \( P \).
   - The client then computes the ciphertext \( C \) as \( C = P^e \bmod N \).

3. **Decryption Process**:
   - The server receives the ciphertext \( C \) and decrypts it using textbook RSA decryption to recover the padded message \( P' \).
   - The server then removes the OAEP padding from \( P' \) to recover \( R' \).
   - The server truncates \( R' \) to its least significant 1024 bits and sets the key \( K \) to the 256-bit value SHA-256\((R')\).

By incorporating OAEP padding, the protocol gains the following security properties:
- **Probabilistic Encryption**: OAEP ensures that the same plaintext will encrypt to different ciphertexts, making it resistant to chosen plaintext attacks.
- **Semantic Security**: The use of OAEP makes the encryption scheme semantically secure, meaning that an adversary cannot gain any partial information about the plaintext from the ciphertext.
- **Resistance to Chosen Ciphertext Attacks**: OAEP is designed to be secure against chosen ciphertext attacks, which is crucial for the IND-CCA security notion.

This modification is minimally invasive because it only requires adding a padding step before encryption and a corresponding unpadding step after decryption. The rest of the protocol, including the use of SHA-256 for key derivation and the authenticated encryption scheme, remains unchanged.
