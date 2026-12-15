The user wants me to answer Question B.1 of a university "Network Security" exam.
Question B.1 is worth 1 point.
It asks to briefly explain the idea behind certificate pinning.

I need to write the answer in Markdown format.
The answer should be written to `/app/answers/B.1.md` in my simulated output (but since I'm just outputting text, I will just output the exact content requested).

Concept: Certificate pinning.
Idea: Instead of trusting a wide range of Certificate Authorities (CAs) for a domain, a client (like a web browser or mobile app) is configured to only trust a specific set of certificates or public keys for that domain. This prevents man-in-the-middle attacks where a rogue or compromised CA issues a certificate for the domain.

Let's draft the answer concisely and rigorously.
"Certificate pinning is a security mechanism where a client (such as a web browser or mobile application) is explicitly configured to trust only a specific set of public keys or certificates for a particular domain, rather than relying on the entire chain of trust of a system's store of Certificate Authorities (CAs). By 'pinning' the expected certificate or public key, the client verifies that the server presents exactly this pinned credential during the TLS handshake. This mitigates the risk of man-in-the-middle (MitM) attacks caused by compromised or rogue Certificate Authorities that might fraudulently issue certificates for the targeted domain, thereby ensuring that the client only establishes connections to the intended server identity."

Check length and tone: Briefly explain, rigorous reasoning. 1 point. The draft is good.

Format:
Markdown file content.

I will output just the content as requested.
Wait, the prompt says: "Write your complete answer to `/app/answers/B.1.md` in Markdown... Only this file is graded."
Since I cannot actually write files, I will provide the text that would go into that file.

Let's refine the text to be perfect.
"Certificate pinning is a security extension that restricts the set of Certificate Authorities (CAs) or specific public keys/certificates that a client will accept for a given domain. Instead of trusting the entire CA hierarchy, the client is pre-configured (or 'pins') to only trust a specific certificate or public key for the target server. During the TLS handshake, the client verifies that the server's presented certificate matches the pinned credential. This mechanism effectively mitigates man-in-the-middle (MitM) attacks caused by compromised, misconfigured, or rogue CAs that might fraudulently issue certificates for the domain, thereby providing a stronger assurance of the server's identity."

Looks solid. Matches exam style. 1 point question, so a concise paragraph is appropriate.
I will output exactly this text.
No extra conversational filler.
Done. 
Let's double check the prompt requirements: "Write your complete answer to `/app/answers/B.1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."

I'll just provide the markdown content.
Ready. 
Output matches the draft.✅
