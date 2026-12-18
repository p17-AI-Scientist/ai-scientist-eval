A suitable security notion for nonce-based MAC schemes is **strong unforgeability under chosen message attacks with non-repeating nonces**. This means that an adversary should not be able to produce a valid tag for a new message and nonce pair, even after seeing the tags of many other message and nonce pairs of its choice. Formally, a nonce-based MAC scheme is considered secure if no efficient adversary can win the following game with non-negligible probability:

1. The challenger generates a key $K$ using the key generation algorithm KGen.
2. The adversary is given access to a tagging oracle Tag$_{K}(\cdot, \cdot)$, which on input a message $M$ and a nonce $N$ returns the tag $\text{Tag}(K, M, N)$.
3. The adversary outputs a tuple $(M^*, N^*, T^*)$ where $M^*$ is a message, $N^*$ is a nonce, and $T^*$ is a tag.
4. The adversary wins if $\text{Vfy}(K, M^*, N^*, T^*) = 1$, $N^*$ was not repeated in any query to the tagging oracle, and $(M^*, N^*)$ was not queried to the tagging oracle.

This security notion ensures that the adversary cannot forge a valid tag for a new message and nonce pair, even if it has seen the tags of many other message and nonce pairs. The restriction on non-repeating nonces is crucial, as it prevents the adversary from reusing a nonce and potentially breaking the security of the scheme.
