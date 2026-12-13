The question asks about the type(s) of keys included in a Certificate Signing Request (CSR) submitted to a Certificate Authority (CA).
A CSR contains:
- The public key of the entity requesting the certificate.
- The identity of the entity (Distinguished Name, subject).
- The signature of the entity (computed over the CSR contents using the corresponding private key, which proves possession of the private key).
The private key is *never* part of the CSR. It stays with the requester.
So the answer should focus on the public key.

Wait, the question says "Explain which type(s) of key(s) are part of your certificate signing request."
Answer: Only the public key is part of the CSR. The corresponding private key is kept secret by the requester. The CSR also contains a signature created with the private key to prove possession, but the key material itself only includes the public key.

Let's draft a concise, rigorous answer.
Key points:
1. The CSR contains the entity's **public key**.
2. It does *not* contain the corresponding **private key**, which must remain strictly confidential.
3. The CSR is signed with the private key to prove possession of the corresponding public key, but the private key itself is not transmitted.
4. Therefore, the only cryptographic key material transmitted in the CSR is the public key.

Let's verify standard PKI knowledge. Yes, a CSR (PKCS#10) includes a subject's public key, subject distinguished name, and a signature over these fields made with the private key. The private key is never sent.
So the answer is straightforward: only the public key.

Draft:
When submitting a Certificate Signing Request (CSR) to a Certificate Authority (CA), the only cryptographic key material included in the request is your **public key**. The corresponding **private key** is never transmitted and must remain securely stored on your local system. 

To ensure the validity of the request, the CSR contains a digital signature generated using your private key over the CSR contents (including the public key and identity information). This signature cryptographically proves to the CA that you possess the private key corresponding to the submitted public key, satisfying the key possession requirement without exposing the private key. Thus, the CSR exclusively carries the public key.

Check if any other keys are needed. Sometimes intermediate keys or chain, but those aren't part of the *requesting* party's CSR typically, just the main key pair's public key. The question asks "which type(s) of key(s) are part of your certificate signing request." Public key is the correct and complete answer.

Format: Markdown.
Done. 
I will write out the response. 
Self-Correction/Refinement during thought: 
Could it be asking about RSA vs ECC? "type(s) of key(s)" might just mean public vs private. I'll explicitly state public key and clarify private key is not included.
The explanation covers it perfectly.
Proceed. 
Output matches the draft. 
Ready. 
[Output Generation] -> *Proceeds*
