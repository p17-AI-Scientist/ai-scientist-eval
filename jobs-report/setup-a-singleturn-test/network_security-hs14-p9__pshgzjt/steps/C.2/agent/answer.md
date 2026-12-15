# Answer to Question C.2

Yes, storing the keys used to check code signatures in publicly readable files poses a significant security risk. Here's why:

1. **Key Exposure**: If the keys are publicly readable, an attacker can easily access and extract them. This defeats the purpose of using cryptographic signatures, as the attacker now has the means to forge signatures.

2. **Signature Forgery**: With access to the private keys, an attacker can create malicious software and sign it with the stolen key. This signed malware would then be accepted by the system as legitimate, allowing the attacker to bypass the security measure.

3. **Man-in-the-Middle Attacks**: An attacker could intercept and alter legitimate software updates or downloads. By re-signing the altered software with the stolen key, the attacker could distribute malware that appears to be from a trusted source.

4. **Loss of Trust**: If the keys are compromised, the entire trust model of the code signing system is undermined. Users and systems can no longer trust that signed software is genuinely from the claimed developer.

To mitigate this risk, the keys should be stored securely, such as in a hardware security module (HSM) or a secure enclave, and accessed only when necessary for signature verification. This ensures that the keys remain protected and reduces the risk of compromise.
