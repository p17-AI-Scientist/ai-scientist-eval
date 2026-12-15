# Problem 1, Question E

A suitable security notion for nonce-based MAC schemes is **strong unforgeability**. This security notion ensures that an adversary cannot produce a valid tag for a new message and nonce pair, even after seeing the tags of multiple messages. Here is a brief definition and explanation:

1. **Definition of Strong Unforgeability:**
   - A nonce-based MAC scheme is strongly unforgeable if no efficient adversary can produce a valid tag for a message and nonce pair that it has not queried before, with non-negligible probability, even after seeing the tags of multiple messages. This means that given access to the tagging oracle, the adversary cannot produce a valid tag for a message and nonce pair that it has not queried before.

2. **Explanation:**
   - **Tagging Oracle:** The adversary has access to a tagging oracle that provides tags for message and nonce pairs of the adversary's choice. This simulates the real-world scenario where an adversary might observe legitimate tags.
   - **Non-negligible Probability:** The probability of the adversary successfully producing a valid tag for a new message and nonce pair should be negligible. This ensures that the scheme is secure against forgery attempts.
   - **Strong Unforgeability:** The security notion is "strong" because it requires that the adversary cannot produce any valid tag for a new message and nonce pair, not just a tag that has not been explicitly queried.
