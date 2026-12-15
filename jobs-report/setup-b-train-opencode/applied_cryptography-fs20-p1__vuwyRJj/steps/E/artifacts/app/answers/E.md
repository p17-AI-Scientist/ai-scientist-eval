# Problem 1E: Security Notion for Nonce-Based MAC Schemes

A suitable security notion for nonce-based MAC schemes is **strong unforgeability under chosen message attacks (SUF-CMA)**. This security notion ensures that an adversary cannot forge a valid tag for a new message, even after observing tags for other messages. Here's a brief definition:

## Strong Unforgeability under Chosen Message Attacks (SUF-CMA)

1. **Setup**: The adversary is given access to a tagging oracle that generates tags for messages of the adversary's choice. The adversary does not have access to the secret key $K$ or the nonce $N$.
2. **Query Phase**: The adversary can query the tagging oracle with any message $M$ of its choice. The oracle responds with the tag $T$ and the updated nonce $N'$.
3. **Forgery**: The adversary wins the game if it can produce a valid tag $T^*$ for a new message $M^*$ that it has not queried before. The forgery is considered valid if $\text{Vfy}(K, N', M^*, T^*) = \text{true}$.
4. **Success**: The adversary's success is measured by its advantage $\text{Adv}$, which is the probability that it can produce a valid forgery minus the probability that it guesses correctly without any advantage.

### Answer to Problem 1E

To summarize, a suitable security notion for nonce-based MAC schemes is strong unforgeability under chosen message attacks (SUF-CMA). This notion ensures that an adversary cannot forge a valid tag for a new message, even after observing tags for other messages. The security notion involves a setup phase, a query phase, a forgery phase, and a success measurement based on the adversary's advantage.