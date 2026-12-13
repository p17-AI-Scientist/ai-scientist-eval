# Problem 4 (25 points)

## Problem context

This question concerns the TLS protocol.

## Question A (4 points)

### What are the main security goals of the TLS Protocol?

The main security goals of the TLS (Transport Layer Security) protocol are as follows:

1. **Confidentiality**: TLS ensures that the data transmitted between the client and the server is encrypted, preventing eavesdroppers from understanding the communication. This is achieved through the use of symmetric encryption algorithms.

2. **Integrity**: TLS provides mechanisms to ensure that the data received is not altered in transit. This is typically achieved through the use of message authentication codes (MACs) or hash functions.

3. **Authentication**: TLS allows for the authentication of the communicating parties. In most cases, this involves the server authenticating itself to the client using digital certificates. Client authentication can also be performed if required.

4. **Forward Secrecy**: TLS supports forward secrecy, which ensures that even if the long-term keys used in the TLS handshake are compromised, past session keys will not be compromised. This is achieved through the use of ephemeral key exchange algorithms such as Diffie-Hellman.

5. **Replay Attack Protection**: TLS includes mechanisms to protect against replay attacks, where an attacker captures and retransmits valid data to achieve a fraudulent purpose. This is typically achieved through the use of sequence numbers or timestamps.

These security goals collectively ensure that the communication over a network is secure and reliable.