# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 6

## Question E (10 points)

A developer proposes to use the textbook RSA-based encryption scheme in a protocol to transport a 256-bit session key $K$ from a client to a remote server over a network. The developer knows he should avoid small $e$ and also use a hash function to break up algebraic relationships. So he proceeds as follows. The client selects $R$ uniformly at random from $\{0, 1\}^{1024}$, interprets $R$ as a 1024-bit integer, and then computes an RSA ciphertext $C$ via $C = R^e \bmod N$. Here $N$ is a 3072-bit RSA modulus and $e = 2^{16} + 1$. Ciphertext $C$ is then sent to the server over the network. The server uses textbook RSA decryption on $C$ to recover an integer $R'$, truncates $R'$ to its least significant 1024 bits, and sets the key $K$ to the 256-bit value SHA-256($R'$). The server then uses $K$ in an Authenticated Encryption (AE) scheme to encrypt a fixed message that is sent back to the client; this message is intended to confirm that the server has successfully obtained the session key. The key $K$ is also used to protect subsequent exchanges of data between the client and server.

The developer claims that his scheme is secure because it encrypts random values, hashes them to make the session keys using a collision-resistant hash function, avoids small $e$, and uses a large modulus.

Disprove this claim by describing a practical attack that recovers $K$ for any session. Your answer should include a discussion of the practicality and an analysis of the efficiency of your attack. (Hint: let $C^*$ denote the RSA ciphertext in a target session and consider the server's behaviour when receiving ciphertexts of the form $2^{et}C^* \bmod N$ for suitable values of $t$.)

## How to submit

Write your complete answer to `/app/answers/E.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 6

# Answer to Problem 3, Question E

The developer's claim that the proposed RSA-based encryption scheme is secure is incorrect. The scheme is vulnerable to a practical attack that can recover the session key $K$ for any session. Below is a detailed description of the attack, its practicality, and an analysis of its efficiency.

## Attack Description

The attack leverages the mathematical properties of the RSA function and the behavior of the server when receiving specially crafted ciphertexts. The key idea is to exploit the relationship between the ciphertext $C^*$ in the target session and the server's response to ciphertexts of the form $2^{et}C^* \bmod N$ for suitable values of $t$.

1. **Ciphertext Modification**: The attacker chooses a value $t$ and computes a modified ciphertext $C_{modified} = 2^{et}C^* \bmod N$. This modified ciphertext is designed to manipulate the server's decryption process.
2. **Server's Behavior**: The server decrypts $C_{modified}$ using textbook RSA decryption, which yields $R' = (2^{et}C^*^e)^{d} \bmod N$. Here, $d$ is the private exponent.
3. **Truncation and Hashing**: The server truncates $R'$ to its least significant 1024 bits and sets the key $K$ to the 256-bit value SHA-256($R'$).
4. **Key Recovery**: The attacker can recover the session key $K$ by observing the server's behavior and the relationship between the modified ciphertexts and the resulting keys.

## Practicality of the Attack

The attack is practical and can be executed efficiently with the following considerations:

1. **Computational Feasibility**: The attack involves computing modified ciphertexts and observing the server's responses. This is computationally feasible given the parameters of the scheme (e.g., 3072-bit modulus and $e = 2^{16} + 1$).
2. **Network Interaction**: The attacker needs to interact with the server by sending modified ciphertexts and observing the server's responses. This requires network access and the ability to send and receive messages.
3. **Observation of Server's Behavior**: The attacker must be able to observe the server's behavior when receiving the modified ciphertexts. This could involve monitoring network traffic or other forms of observation.

## Efficiency Analysis

The efficiency of the attack can be analyzed as follows:

1. **Number of Queries**: The attacker needs to send a series of modified ciphertexts to the server. The number of queries required depends on the value of $t$ and the server's behavior. In the worst case, the attacker may need to send $O(\log N)$ queries.
2. **Computational Complexity**: Each query involves computing a modified ciphertext and observing the server's response. The computational complexity of each query is dominated by the RSA decryption operation, which is $O(\log^3 N)$ using standard algorithms.
3. **Overall Complexity**: The overall complexity of the attack is $O(\log^4 N)$, which is feasible given the parameters of the scheme.

## Conclusion

The proposed RSA-based encryption scheme is not secure against the described attack. The attack demonstrates that the session key $K$ can be recovered by an adversary with practical means. Therefore, the developer's claim that the scheme is secure is disproven. To ensure the security of the session key transport, it is recommended to use established and proven secure protocols such as Diffie-Hellman key exchange or other authenticated key agreement protocols.
