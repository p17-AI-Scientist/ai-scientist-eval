We need to produce a markdown file with answer for Question D: sketch proof that EtM (Encrypt-then-MAC) is generically secure as an AE scheme. Need to state security assumptions about component schemes. Provide rigorous reasoning.

We need to output content that will be saved as /app/answers/D.md.

Thus we produce markdown with headings, description, theorem statement, proof outline, advantage bound: Adv_AE ≤ Adv_IND-CPA + Adv_MAC + negligible factors (like collision probability). Use standard definitions: encryption scheme IND-CPA secure, MAC strongly unforgeable (SUF-CMA) maybe. Show confidentiality (IND-CPA) and integrity (INT-CTXT) for EtM.

Proof sketch: define hybrid games. For IND-CPA, show that any adversary distinguishing ciphertexts can be used to break IND-CPA of underlying encryption (ignoring MAC verifications). Use that MAC verification is deterministic and independent of plaintext; thus ciphertexts include tag, but tag is pseudorandom (if MAC is UF-CMA). Show that replacing the MAC with random tag makes negligible difference.

For INT-CTXT, show that any forgery leads to MAC forgery (or collision). Show that if adversary produces a new ciphertext that passes verification, then either they reproduced a tag for a previously seen ciphertext (replay) which is not a new ciphertext (since ciphertext includes IV and MAC). Or they produce new ciphertext; then they must produce valid MAC for the new ciphertext, which contradicts MAC unforgeability. Also need encryption scheme to be deterministic? Not necessarily; can use random IV. Decryption first verifies MAC; if tag verifies, then decrypts cipher. If MAC is unforgeable, cannot produce new pair.

Thus EtM is generically secure.

Provide final bound: Adv_AE^EtM ≤ Adv_IND-CPA^E + Adv_UF-CMA^M + q^2/2^n (collision) etc.

Write in exam style.

Let's produce markdown.