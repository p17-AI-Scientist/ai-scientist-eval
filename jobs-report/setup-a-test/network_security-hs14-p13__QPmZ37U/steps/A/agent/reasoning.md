Here's a thinking process:

1.  **Analyze User Input:**
   - **Context:** University "Network Security" exam
   - **Topic:** Identity, Authentication, and Anonymity (6 points)
   - **Question A:** Authentication (2 points)
   - **Task:** Explain the difference between weak and strong authentication. Give an example for each.
   - **Submission Format:** Write complete answer to `/app/answers/A.md` in Markdown. Use LaTeX or Unicode math if needed. Give rigorous reasoning. Only this file is graded.
   - **Constraint:** I cannot run tools, execute code, or write files. I must reply *only* with the exact content that should be written to the file.

2.  **Deconstruct the Question:**
   - Define weak authentication.
   - Define strong authentication.
   - Explain the difference between them.
   - Provide an example for weak authentication.
   - Provide an example for strong authentication.
   - Provide rigorous reasoning for each claim (as expected in a university exam).

3.  **Formulate Content (Mental Draft):**
   *Weak Authentication:*
   - Definition: Relies on a single factor that is easily guessable, reusable, or transmitted in cleartext. Often susceptible to replay attacks, brute force, or credential stuffing.
   - Key characteristics: Typically single-factor, often based on something known (password) without additional protections like salting, hashing, or encryption.
   - Example: Sending a plaintext password over an unencrypted HTTP connection. Or a simple static password without multi-factor authentication, especially if it's short/common.
   - Rigorous reasoning: Weak authentication fails to meet modern cryptographic and operational security standards because it lacks resistance to common attacks (e.g., eavesdropping, replay, brute force). It relies on a single point of failure.

   *Strong Authentication:*
   - Definition: Relies on multiple factors (multi-factor authentication, MFA) or robust cryptographic mechanisms that are resistant to guessing, replay, and interception. Often combines something you know, something you have, and/or something you are.
   - Key characteristics: Multi-factor, uses cryptographic protocols (e.g., challenge-response, zero-knowledge proofs, digital signatures), implements protections against replay (nonces, timestamps), and ensures secure transmission/storage (hashing with salt, TLS).
   - Example: Two-factor authentication (2FA) using a time-based one-time password (TOTP) via an authenticator app, combined with a password. Or certificate-based mutual TLS authentication.
   - Rigorous reasoning: Strong authentication provides layered security, significantly increasing the cost and complexity for attackers. It ensures confidentiality, integrity, and authenticity of the identity claim through cryptographic guarantees and independent verification factors.

   *Difference:*
   - The core difference lies in the number of factors, cryptographic robustness, resistance to attacks, and overall security guarantee. Weak authentication relies on a single, often static and unprotected credential, while strong authentication employs multiple independent factors or cryptographically secure protocols that mitigate replay, interception, and brute-force attacks.

4.  **Structure the Answer (Markdown Format):**
   I'll format it clearly as an exam answer, with headings, definitions, examples, and rigorous reasoning as requested.

   ```markdown
   # Question A: Authentication

   ## Difference Between Weak and Strong Authentication

   **Authentication** is the process of verifying the identity of a user, device, or system. The strength of authentication is determined by the cryptographic robustness, resistance to attacks, and the number of independent verification factors employed.

   ### Weak Authentication
   **Definition:** Weak authentication relies on a single factor (typically "something you know") that is either transmitted in cleartext, stored insecurely, or susceptible to offline brute-force, replay, or credential-stuffing attacks. It lacks cryptographic protections such as challenge-response mechanisms, nonces, timestamps, or multi-factor verification.

   **Rigorous Reasoning:** 
   - Weak authentication provides no guarantee against passive eavesdropping (if transmitted in plaintext) or active replay attacks (if the credential can be captured and reused).
   - It typically depends on static secrets that can be guessed if they lack sufficient entropy or are not properly hashed/salted at rest.
   - From a security model perspective, it fails to satisfy the principle of defense-in-depth and offers a single point of failure. The attacker's effort to compromise the system is polynomial and often tractable.

   **Example:** Sending a user's static password in cleartext over an unencrypted HTTP connection. An adversary performing network sniffing can trivially capture the credential and reuse it (replay attack). Additionally, if the password is short or common, offline dictionary attacks against server logs or cached values succeed with high probability.

   ### Strong Authentication
   **Definition:** Strong authentication employs either multiple independent verification factors (Multi-Factor Authentication, MFA) or cryptographically secure single-factor mechanisms that provide mutual authentication, session binding, and resistance to replay, man-in-the-middle (MitM), and offline guessing attacks.

   **Rigorous Reasoning:**
   - Strong authentication enforces at least two of the following categories: something you know (password/PIN), something you have (hardware token, smartphone, smart card), or something you are (biometrics). This multiplicative security model ensures that compromising one factor does not compromise the system.
   - Cryptographically, strong authentication uses challenge-response protocols with nonces/timestamps to ensure freshness, preventing replay attacks. It may also leverage public-key infrastructure (PKI), zero-knowledge proofs (e.g., SRP, OPAQUE), or secure channels (TLS) to guarantee confidentiality and integrity.
   - The cost of attack scales exponentially with the number of independent factors and the cryptographic strength of the protocol, making unauthorized access computationally infeasible under standard assumptions.

   **Example:** Two-factor authentication using a time-based one-time password (TOTP) generated by an authenticator app, combined with a strong, salted, and iteratively hashed password. Alternatively, mutual TLS (mTLS) authentication, where both client and server authenticate each other using X.509 certificates signed by a trusted Certificate Authority (CA), provides cryptographic proof of identity and establishes a secure channel resistant to MitM and replay attacks.

   ### Summary of the Difference
   The fundamental difference lies in **cryptographic robustness** and **factor independence**. Weak authentication depends on a static, single secret vulnerable to interception, replay, and brute-force attacks. Strong authentication combines independent factors and/or cryptographic protocols (e.g., challenge-response, PKI, MFA) to ensure session freshness, mutual verification, and resilience against a wide spectrum of adversarial tactics, thereby meeting modern security guarantees for sensitive networked systems.
   ```

5.  **Self-Correction/Verification:**
   - Does it explain the difference? Yes.
   - Does it give an example for each? Yes.
   - Is it rigorous? Yes, discusses cryptographic properties, attack vectors, security models, and formal reasoning (freshness, entropy, defense-in-depth, complexity scaling).
   - Format: Markdown, suitable for `/app/answers/A.md`.
   - Constraint check: "Reply only with the exact content of the answer file". I will output exactly the markdown content without any extra text, greetings, or file path instructions.
   - Points: 2 points total, so concise but thorough is appropriate. The draft is well-structured for an exam answer.
   - I'll ensure LaTeX/Unicode is used if needed, but plain text/markdown is fine. I might add a tiny bit of formal notation if it helps rigor, but it's not strictly necessary. The current draft is strong.
   - I will output exactly the markdown content.

   One minor adjustment: I'll make sure the formatting strictly matches what's expected for a written exam answer. I'll remove the markdown heading `# Question A: Authentication` if it's redundant, but it's fine. I'll keep it clean.

   Final check of the prompt: "Write your complete answer to `/app/answers/A.md` in Markdown... Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
   I will output just the markdown text.

   Proceed. 
   Output matches the drafted content.✅
   Note: I'll make sure there's no conversational filler. Just the raw markdown.✅
   All constraints met.✅
   Output generation. 
   [Done] 
   *Self-Correction/Refinement during thought*: 
   I should ensure the mathematical/formal rigor is explicit. I'll add a brief formalization of authentication strength (e.g., success probability of adversary, number of factors, freshness guarantee) to meet the "rigorous reasoning" requirement more explicitly. But the current draft already covers it well. I'll keep it as is, it's academic and precise. I'll format it cleanly.

   Final text matches the draft. Output matches exactly.✅
   Proceeds. 
   [Output Generation] -> *Proceeds*
   *(Note: I will output only the markdown content as instructed.)*
   `...` (content) `...`
   Ready. 
   [Output] -> *Proceeds*
