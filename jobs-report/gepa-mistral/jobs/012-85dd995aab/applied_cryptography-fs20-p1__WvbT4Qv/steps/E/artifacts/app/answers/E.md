# Problem 1, Question E: Security Notion for Nonce-Based MAC Schemes

## Security Notion

A suitable security notion for nonce-based MAC schemes is **strong unforgeability under chosen message attacks (SUF-CMA)**. This security notion ensures that an adversary cannot forge a valid tag for a new message, even if they have access to tags for other messages.

## Explanation of Strong Unforgeability

1. **Adversary Model:** The adversary has access to a tagging oracle but not the verification oracle. The adversary can request tags for messages of their choice, but they should not be able to produce a valid tag for a new message that they have not seen before.

2. **Security Goal:** The adversary should not be able to produce a valid tag for a new message with non-negligible probability. This means that the adversary cannot forge a tag that the legitimate sender could have produced.

3. **Nonce Uniqueness:** The security notion also requires that each nonce is used only once for a given key. This ensures that each message is unique and prevents replay attacks.
