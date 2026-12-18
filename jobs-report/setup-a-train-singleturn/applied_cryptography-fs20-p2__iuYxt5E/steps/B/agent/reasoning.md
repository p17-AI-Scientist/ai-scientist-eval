The task: produce answer to Question B: describe each of the three composition options (Encrypt-then-MAC, MAC-then-Encrypt, Encrypt-and-MAC). Should be rigorous, exam style, in Markdown file B.md. Provide description of how to use KGen_E and KGen_M, steps for encryption and decryption, verification. Probably note security properties: EtM is secure, MtE not, E&M partially.

But just ask: "describe each of these options." So need to describe the composition methods: the algorithms for key generation, encryption, decryption, verification.

Will provide formal definitions: constructs AE scheme (KGen, Enc, Dec) from components.

Will include notation: keys k_E from KGen_E, k_M from KGen_M.

For EtM: encrypt plaintext, compute MAC over ciphertext, output (C, T). On decryption: verify MAC first, then decrypt.

For MtE: compute MAC over plaintext, then encrypt both plaintext and MAC together, output ciphertext. Decrypt then verify after decryption.

For E&M: compute ciphertext by encryption, compute MAC over plaintext (or over ciphertext?) Actually encrypt-and-MAC typically does both independently: compute ciphertext C = Enc_kE(M); compute tag T = Tag_kM(M) or optionally over C. Output (C,T). Decrypt: compute Tag on the ciphertext or plaintext, verify, then decrypt.

Will also note typical recommendations: EtM is provably secure, MtE may be insecure (e.g., may leak; can be secure if MAC encrypts after MAC with proper separation), but generally not recommended. E&M also insecure because MAC does not bind ciphertext to MAC key.

Provide bullet list; also diagram maybe.

Will give rigorous description.

Proceed to final answer.