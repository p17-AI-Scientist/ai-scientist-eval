## Question E (10 points)

A developer proposes to use the textbook RSA-based encryption scheme in a protocol to transport a 256-bit session key $K$ from a client to a remote server over a network. The developer knows he should avoid small $e$ and also use a hash function to break up algebraic relationships. So he proceeds as follows. The client selects $R$ uniformly at random from $\{0, 1\}^{1024}$, interprets $R$ as a 1024-bit integer, and then computes an RSA ciphertext $C$ via $C = R^e \bmod N$. Here $N$ is a 3072-bit RSA modulus and $e = 2^{16} + 1$. Ciphertext $C$ is then sent to the server over the network. The server uses textbook RSA decryption on $C$ to recover an integer $R'$, truncates $R'$ to its least significant 1024 bits, and sets the key $K$ to the 256-bit value SHA-256($R'$). The server then uses $K$ in an Authenticated Encryption (AE) scheme to encrypt a fixed message that is sent back to the client; this message is intended to confirm that the server has successfully obtained the session key. The key $K$ is also used to protect subsequent exchanges of data between the client and server.

The developer claims that his scheme is secure because it encrypts random values, hashes them to make the session keys using a collision-resistant hash function, avoids small $e$, and uses a large modulus.

Disprove this claim by describing a practical attack that recovers $K$ for any session. Your answer should include a discussion of the practicality and an analysis of the efficiency of your attack. (Hint: let $C^*$ denote the RSA ciphertext in a target session and consider the server's behaviour when receiving ciphertexts of the form $2^{et}C^* \bmod N$ for suitable values of $t$.)

## How to submit

Write your complete answer to `/app/answers/E.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
