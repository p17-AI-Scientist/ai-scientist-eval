## Authentication: weak vs. strong

**Weak authentication** establishes only low assurance that a claimed identity is genuine. It typically relies on a single, reusable secret—such as a static password—that can be guessed, observed, phished, reused, or replayed. Complex password rules do not by themselves make authentication strong if the credential remains a single reusable factor and is not bound to a fresh session.

*Example:* A username and password submitted over an unprotected HTTP connection. An eavesdropper can capture the password and later replay it to impersonate the user.

**Strong authentication** establishes high assurance by combining independent authentication factors and/or by using cryptographic proof that is fresh, bound to the specific login session, and resistant to replay and impersonation. It may also provide mutual authentication and protection against phishing.

*Example:* A FIDO2/WebAuthn login in which a hardware authenticator signs a server-provided challenge with a private key bound to the legitimate website origin, optionally combined with a PIN or biometric. An attacker who observes the login cannot replay the signature, and a phishing site cannot obtain a valid signature for the real origin.

Thus, the difference is not merely “simple password” versus “complicated password,” but the level of assurance and the resistance to guessing, interception, replay, phishing, and impersonation.
