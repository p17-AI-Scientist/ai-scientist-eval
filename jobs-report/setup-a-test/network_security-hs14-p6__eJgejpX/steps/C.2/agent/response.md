

In a Certificate Signing Request (CSR), only the **public key** is included.

**Rigorous Reasoning:**

1. **Key Pair Generation**: To establish a secure identity, the applicant must generate an asymmetric key pair consisting of a private key and a corresponding public key (e.g., RSA or ECC). 
2. **Confidentiality of the Private Key**: Security protocols dictate that the private key must remain strictly confidential and reside only on the applicant's local machine. It is never transmitted over the network and is explicitly excluded from the CSR.
3. **Structure and Purpose of the CSR**: The CSR is a standardized data structure that contains the applicant's identity information (Distinguished Name) and the **public key**. The primary purpose of embedding the public key in the CSR is for the Certificate Authority (CA) to extract it and bind it to the subject's identity within the final issued X.509 certificate.
4. **Proof of Possession (PoP)**: While the private key is not part of the CSR's payload, it is used to cryptographically sign the CSR itself. This signature allows the CA to verify that the applicant actually possesses the private key corresponding to the public key in the request, satisfying the "Proof of Possession" requirement before issuing the certificate.

Therefore, the only type of key transmitted and stored within the CSR is the **public key**.