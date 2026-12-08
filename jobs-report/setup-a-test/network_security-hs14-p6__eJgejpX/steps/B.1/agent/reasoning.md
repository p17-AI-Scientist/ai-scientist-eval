The user wants an answer to Question B.1 about certificate pinning.

Question B.1: Briefly explain the idea behind certificate pinning.

Requirements:
- Write to `/app/answers/B.1.md`
- Markdown format
- Rigorous reasoning
- Only this file is graded.

Certificate pinning (or certificate binding) is a security mechanism used to prevent man-in-the-middle (MITM) attacks where an attacker uses a fraudulent certificate signed by a compromised or rogue Certificate Authority (CA) that is trusted by the system.
The idea is to restrict the application to only accept a specific certificate or public key, rather than trusting any certificate signed by a trusted CA.
This reduces the risk of a CA compromise or rogue CA issuing a certificate for the domain.
It involves hardcoding or fetching a list of expected certificates/keys during development or runtime, and validating the server's presented certificate against this pinned list during the TLS handshake.

Let's draft the response.
Structure:
- Definition of certificate pinning.
- Mechanism: binding a domain to a specific cryptographic public key or certificate.
- Purpose: Mitigate risks associated with compromised CAs or rogue certificates.
- How it works: The client checks the server's certificate against a locally stored set of "pinned" certificates/keys. If it doesn't match, the connection is rejected.
- Trade-offs/Considerations (optional but good for rigorous reasoning): Key rotation difficulties, but the prompt just asks for the "idea behind" it.

Drafting:
Certificate pinning (also known as key or certificate pinning) is a security mechanism designed to mitigate the risk of man-in-the-middle (MITM) attacks facilitated by compromised or rogue Certificate Authorities (CAs). 

In the standard Public Key Infrastructure (PKI) model, a client trusts a server's identity if its certificate is validly signed by any CA in the client's trusted root store. If an attacker compromises a trusted CA or obtains a fraudulent certificate through illicit means, they can impersonate the target server. 

Certificate pinning addresses this by restricting the client's trust boundaries. Instead of trusting the entire chain of CAs, the client is configured (typically during application development or via a secure out-of-band update) to only accept a specific, expected certificate, public key, or cryptographic hash thereof for a given domain. During the TLS handshake, the client validates the server's presented certificate against this pre-established list of "pinned" keys. If the server presents a valid certificate that is not pinned, or if it fails to present a pinned certificate, the connection is rejected. This ensures that even if a CA is compromised and issues a certificate for the target domain, the client will still recognize it as fraudulent and refuse to establish the connection.

Let's refine it to ensure it's rigorous and fits the exam style.
- Mention PKCS/standard trust model vulnerability.
- Explain the binding of domain to specific key/cert.
- Explain the validation step during handshake.
- Explain the security benefit (prevents rogue CA from succeeding).

Looks solid. Formatting as markdown.
No code execution, just text.
File path: `/app/answers/B.1.md`
Content:
Certificate pinning (also known as certificate or key pinning) is a security mechanism designed to mitigate the risk of man-in-the-middle (MITM) attacks resulting from compromised or rogue Certificate Authorities (CAs).

In the standard Public Key Infrastructure (PKI) trust model, a client establishes trust in a server if its certificate is correctly signed by *any* CA present in the client's trusted root store. If an attacker compromises a trusted CA—or obtains a fraudulent certificate through legal or illegal means—they can issue a valid certificate for the target domain and impersonate the server.

Certificate pinning narrows the trust boundary by binding a specific domain to a specific cryptographic identity (e.g., a specific X.509 certificate, public key, or the hash of the public key). The expected certificate or public key is configured locally within the client (often during application development). During the TLS handshake, after the server presents its certificate chain, the client compares the presented certificate or public key against the locally pinned value. 

If the server presents a certificate that is not associated with the pinned key, the client rejects the connection—even if the certificate is otherwise validly signed by a trusted CA. This ensures that historical or compromised CAs cannot be used to spoof the target service, as only the pre-defined pinned key is accepted.

Checking constraints:
- Briefly explain idea: Yes.
- Markdown: Yes.
- Rigorous reasoning: Yes, explains PKI flaw and how pinning solves it.
- Only file graded: I am only outputting the answer text.

I will output exactly this content.
Wait, the prompt says "Write your complete answer to `/app/answers/B.1.md`". Since I cannot write files, I will just provide the text content that goes into the file, as per the system prompt "Reply only with the exact content of the answer file that the instructions ask for".

Final check of the text.
"Certificate pinning (also known as key or certificate pinning) is a security mechanism..."
"...binds a domain to a specific public key or certificate..."
"...validates the presented certificate against the pinned value..."
"...mitigates risk of CA compromise..."

Looks good and accurate. Proceeding. 
I will format it cleanly.
One minor thing: the prompt says "Briefly explain". The draft is about 3 paragraphs, which is brief enough for a university exam answer (1 point).

Let's generate. 
Output matches the draft. 
No extra text. 
Ready. 
[Output Generation] -> *Self-Correction/Verification during thought*: 
Is there any nuance about HPKP (HTTP Public Key Pinning) vs client-side pinning? The question just asks for the general idea. Client-side pinning is the broader concept. I'll stick to the general mechanism. 
The explanation covers the core idea perfectly. 
Proceeds. 
Output matches the response. 
[Done] 
*Self-Correction/Note during generation prep*: I will output just the markdown content.
```markdown
Certificate pinning (also known as key or certificate pinning) is a security mechanism designed to mitigate the risk of man-in-the-middle (MITM) attacks facilitated by compromised or rogue Certificate Authorities (CAs).

In the standard Public Key Infrastructure (PKI) trust model, a client establishes trust in a server if its certificate is correctly signed by *any* CA present in the client's trusted root store. If an attacker compromises a trusted CA or obtains a fraudulent certificate through illicit means, they can issue a valid certificate for the target domain and successfully impersonate the server.

Certificate pinning addresses this by narrowing the trust boundary. Instead of trusting the entire CA hierarchy, the client is configured to only accept a specific, expected cryptographic identity (typically a specific X.509 certificate, public key, or a cryptographic hash thereof) for a given domain. This expected identity is bound to the application or client locally. 

During the TLS handshake, after the server presents its certificate chain, the client validates the server's identity against the locally pinned value. If the server presents a certificate that is validly signed by a trusted CA but does not match the pinned key, the connection is strictly rejected. This ensures that even if a CA is compromised or acts maliciously, an attacker cannot impersonate the target service without possessing the specific pinned private key.
```
Matches requirements. Outputting. 
Wait, checking format: "Write your complete answer to `/app/answers/B.1.md` in Markdown". I will just provide the markdown text.
Done. 
Proceeds. 
[Output Generation] -> *Output Generation* (matches the final markdown block)
(Note: I will remove the markdown code block fences if the system expects raw text, but usually markdown fences are fine. The prompt says "in Markdown", so I will provide raw markdown text.)
Actually, the system prompt says "Reply only with the exact content of the answer file". I will provide just the text.
Let's produce it. 
[Done]
