The user wants me to answer Question B.1 for a university "Network Security" exam.
Question B.1 asks to briefly explain the idea behind certificate pinning.
I need to write the answer in Markdown format to `/app/answers/B.1.md`.

Concept of Certificate Pinning:
- It's a security mechanism to reduce the risk of MITM (Man-in-the-Middle) attacks.
- Normally, TLS relies on the PKI (Public Key Infrastructure) and CA (Certificate Authority) system. Any trusted CA can issue a certificate for a domain, and the client trusts it.
- Certificate pinning involves hardcoding or explicitly specifying the expected certificate or public key (or the issuer of the certificate) within the application/client code or metadata.
- During the TLS handshake, the client compares the server's presented certificate with the pinned certificate/key.
- If they don't match, the connection is terminated, even if the certificate is signed by a valid, trusted CA.

Key points to include:
1.  **Definition**: A method to prevent Man-in-the-Middle (MITM) attacks by restricting the certificates a client will accept from a server.
2.  **Mechanism**: The client application stores (pins) a specific certificate, public key, or CA certificate locally (e.g., in the app code or via HTTP Strict Transport Security - HSTS mechanisms like Expect-CT/Hold).
3.  **Validation**: During the TLS handshake, the client verifies that the server's certificate matches the pinned information.
4.  **Purpose/Effect**: It mitigates risks arising from compromised CAs, mis-issued certificates, or malicious CAs. Even if a CA erroneously issues a certificate for the domain, the client will reject it if it doesn't match the pinned key/cert.
5.  **Trade-off**: Mention that it can make rotation difficult if the pinned key expires or is compromised (though HPKP is deprecated, the concept remains relevant in app-level pinning).

Structure of the answer:
- Start with a clear definition.
- Explain how it works (binding application to a specific certificate/key).
- Explain the security benefit (preventing unauthorized CAs).
- Mention the context (mitigating CA compromise).

Drafting the response:
Certificate pinning is a security mechanism designed to prevent Man-in-the-Middle (MITM) attacks by restricting the set of X.509 certificates that a client will accept from a server. Instead of relying entirely on the general Public Key Infrastructure (PKI) and trusting any certificate signed by a recognized Certificate Authority (CA), the application or client software "pins" (hardcodes or stores) the expected certificate, its public key, or the specific CA that issued it.

During the TLS handshake, the client validates the server's certificate against this pinned data. If the server presents a certificate that does not match the pinned information—even if the certificate is valid and signed by a trusted CA—the connection is immediately terminated. This mechanism effectively mitigates the risks associated with compromised CAs, mis-issued certificates, or malicious actors obtaining certificates for a target domain, as only the pinned key material is accepted.

Refining for "rigorous reasoning":
- Explicitly state the failure mode it addresses (PKI trust model assumes all CAs are perfect, which isn't true).
- Pinning localizes the trust anchor to the application level.

Final Polish:
Certificate pinning is a security mechanism intended to mitigate the risks inherent in the public key infrastructure (PKI) and the trusted certificate authority (CA) system. In a standard TLS handshake, a client trusts any certificate signed by a CA included in its trust store. Certificate pinning hardcodes the expected certificate, public key, or issuing CA within the client application itself.

During the connection establishment, the client compares the server's presented certificate against the pinned data. If the server presents a valid certificate signed by a different CA, or if a CA has been compromised and misissued a certificate, the client rejects the connection. This ensures that only the specific, expected identity is accepted, effectively preventing unauthorized intermediaries or rogue CAs from performing Man-in-the-Middle (MITM) attacks.

This looks solid and accurate. I will output this text.
Format: Markdown file content.
Path: /app/answers/B.1.md (The prompt asks me to write the answer to the file, but since I am an AI model providing the text output, I will provide the text exactly as it should be in the file).

Wait, the prompt says "Write your complete answer to `/app/answers/B.1.md`". Since I cannot execute file writes, I will provide the content intended for that file. The prompt instructions say "Your reply is saved verbatim as that file." So I just output the text.

Content:
Certificate pinning is a security mechanism designed to mitigate the risks associated with the general Public Key Infrastructure (PKI) and the reliance on multiple trusted Certificate Authorities (CAs). Its core idea is to restrict the set of certificates that a client application will accept for a specific server domain.

In a standard TLS handshake, the client trusts any certificate that is cryptographically signed by a CA present in the client's trust store. Certificate pinning bypasses this broad trust model by hardcoding (pinning) a specific certificate, its public key, or the identity of the CA that issued the certificate within the client application itself.

During the TLS handshake, the client validates the server's presented certificate against this pinned data. If the server presents a valid certificate signed by a different CA, or if a CA has been compromised and erroneously issued a certificate for the target domain, the client terminates the connection. This ensures that even if the broader PKI fails or a malicious CA is involved, the application remains secure against Man-in-the-Middle (MITM) attacks by accepting only the explicitly pinned identity.

This is rigorous and covers the "why" and "how".

Final check of the question requirements: "Briefly explain the idea behind certificate pinning."
The drafted answer explains the idea clearly.

I will formulate the final output now.

Reference for "rigorous reasoning":
- Premise: PKI trusts all CAs.
- Flaw: CAs can be compromised or make mistakes.
- Solution: Pin specific key/cert.
- Result: Only that key/cert is trusted, isolating the trust from the global CA list.

I will output the Markdown text now.
