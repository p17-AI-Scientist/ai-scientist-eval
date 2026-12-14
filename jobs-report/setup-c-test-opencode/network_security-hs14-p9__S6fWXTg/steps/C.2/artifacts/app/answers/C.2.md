## Question C.2 (1 point)

### Is Storing Keys in Publicly Readable Files a Security Risk?

Yes, storing the keys used to check code signatures in publicly readable files is a significant security risk. Here are the reasons why:

1. **Key Theft and Misuse**:
   - If the keys are stored in publicly readable files, an attacker can easily access and steal these keys. Once the keys are stolen, the attacker can use them to sign malicious software, making it appear as if it comes from a trusted source.
   - This can lead to the execution of malicious code on systems that trust the compromised keys.

2. **Loss of Trust**:
   - The primary purpose of code signing is to ensure the integrity and authenticity of the software. If the keys are compromised, the trust model breaks down.
   - Users and systems rely on the authenticity of the software to make security decisions. Compromised keys can lead to the execution of malicious software, undermining the trust in the entire system.

3. **Reputation Damage**:
   - For organizations, the compromise of code-signing keys can lead to significant reputational damage. Customers and partners may lose trust in the organization's ability to provide secure software.
   - This can have long-term consequences, including loss of business and legal implications.

4. **Difficulty in Revocation**:
   - Once keys are compromised, revoking them and updating all systems to use new keys can be a complex and time-consuming process. During this transition period, systems remain vulnerable to attacks using the compromised keys.
   - Effective revocation mechanisms, such as certificate revocation lists (CRLs) or Online Certificate Status Protocol (OCSP), must be in place to mitigate this risk.

5. **Compliance and Regulatory Issues**:
   - Many industries have regulatory requirements for the secure handling of cryptographic keys. Storing keys in publicly readable files is likely to violate these requirements.
   - Non-compliance can result in legal penalties, fines, and other regulatory actions.

### Conclusion

Storing the keys used for code signature verification in publicly readable files is a serious security risk. It can lead to key theft, loss of trust, reputational damage, difficulty in revocation, and compliance issues. To mitigate these risks, keys should be stored securely, using access controls and encryption to prevent unauthorized access.