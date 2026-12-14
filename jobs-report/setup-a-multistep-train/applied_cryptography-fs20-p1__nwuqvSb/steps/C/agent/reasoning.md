The user wants an explanation of a "nonce" in the context of cryptography, and why it is attractive to developers to use nonce-based schemes.
This is Question C (2 points) of the Applied Cryptography exam.

Definition of nonce:
A nonce (number used once) is a value that must be unique for each cryptographic operation under a given key. It doesn't necessarily need to be random, but it must not be repeated with the same key. Commonly used in symmetric encryption (e.g., CTR, CBC) and MACs (e.g., CMAC with nonce, or specific nonce-based MACs).

Why attractive to developers:
1. Efficiency: Nonce-based schemes often allow for more efficient implementations compared to stateful schemes (which require keeping track of a counter securely) or stateless schemes (which might require storing a state or using longer keys/tags to prevent stateless collisions, like KMAC or stateless MACs with larger tags, or just standard HMAC which doesn't use nonces but HMAC is not a MAC with a nonce). Wait, actually nonce-based MACs/encryption can be more efficient than stateful ones because the device doesn't need to maintain and persistently store a secure counter state that survives reboots. The nonce is passed by the caller (like a timestamp or a counter in a packet header) and verified by the receiver.
2. Flexibility/Decoupling: The caller controls the nonce. In a network protocol, the sender can increment a local counter or use a timestamp without the cryptosystem itself needing to maintain internal state. This is very attractive for distributed systems.
3. Simplicity: Avoids the complexity of managing secure state across crashes/reboots.

Let's refine the "why attractive" part.
Stateful MACs/Encryption: The implementation maintains a counter. If the device crashes, it must save the state to non-volatile memory to prevent nonce reuse. This is hard and expensive.
Nonce-based (stateless on the crypto side): The caller provides the nonce. The crypto module doesn't need to track state. It just verifies uniqueness (if the receiver can verify it) or trusts the sender (e.g., in a stream where order is enforced).
Actually, the question asks "why it can be attractive to developers to use nonce-based schemes".
Key point: Offloading state management to the application layer. The cryptographic primitive itself is stateless. The application manages the nonces (e.g., packet numbers in TLS, timestamps). This simplifies the crypto library implementation and makes it robust against state loss (crashes).

Structure of the answer:
1. Define nonce: A value that is used only once for a specific key. Uniqueness is critical.
2. Attractiveness:
   - Stateless crypto: The cryptographic scheme itself does not need to maintain internal state (like a counter).
   - Robustness: The scheme survives reboots or state loss because the state (the current counter value) is managed by the application, which can easily persist it.
   - Performance: No overhead for state management inside the crypto library.

Let's write it out clearly.

**What is a nonce?**
In cryptography, a nonce (short for "number used once") is an arbitrary or semi-random number that is used once within a cryptographic communication. For a given key $K$, every invocation of a cryptographic primitive (like an encryption or MAC algorithm) must use a distinct nonce. The requirement is strictly that nonces must not be repeated under the same key; they do not necessarily need to be unpredictable or secret, though randomness is often preferred.

**Why is it attractive to developers?**
1. **Stateless Cryptographic Primitives:** Using nonces allows the cryptographic scheme to be stateless. The caller (application) is responsible for providing the nonce, rather than the cryptographic library maintaining a persistent counter internally.
2. **Robustness against State Loss:** Stateful schemes require the implementation to securely maintain and restore internal state (e.g., a monotonic counter) to prevent reuse across reboots or crashes. This requires secure non-volatile storage and careful design. Nonce-based schemes offload this responsibility to the application layer, where managing state is generally easier and more flexible.
3. **Decoupling:** It decouples the security properties from the local system state. For example, in network protocols, the application can generate nonces based on network time or sequence numbers known to the receiver, simplifying the integration of security into distributed systems.

This covers the requirements perfectly.
I will format it in Markdown as requested.
Check constraints: "Give rigorous reasoning for each claim, as in a written exam."
I should ensure the reasoning for "attractive" is sound.
Reasoning for statelessness: If the primitive is stateless, the crypto module doesn't crash. If the app crashes, the app just picks a new nonce next time.
Reasoning for robustness: Stateful MACs/encryption are vulnerable to state rollback attacks if not handled carefully.

Final check of the text to be generated.
Definition: A nonce is a value used only once per key.
Attractiveness:
1. Simplicity/Statelessness: Crypto library doesn't need to store state.
2. Resilience: Survives reboots.
3. Application control: App knows the best way to generate unique values (e.g., timestamps).

The output should be just the content of `/app/answers/C.md`.
I will write it out.
