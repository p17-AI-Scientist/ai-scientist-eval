# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Applied Cryptography" exam.

# Problem 4 (25 points)

## Problem context

This question concerns the TLS protocol.

## Question A (4 points)

What are the main security goals of the TLS Protocol?

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

The main security goals of the TLS (Transport Layer Security) protocol are as follows:

1. **Confidentiality**: TLS ensures that the data transmitted between the client and the server remains confidential. This is achieved through the use of symmetric encryption, which encrypts the data so that only the intended recipient can decrypt and read it. The encryption keys are negotiated during the TLS handshake process, ensuring that the keys are unique to each session.

2. **Integrity**: TLS provides data integrity, ensuring that the data received is exactly as sent by the other party. This is achieved through the use of message authentication codes (MACs), which are used to verify that the data has not been altered in transit. Any tampering with the data will be detected, ensuring the integrity of the communication.

3. **Authentication**: TLS provides authentication, ensuring that the parties involved in the communication are who they claim to be. This is typically achieved through the use of digital certificates, which are issued by trusted certificate authorities (CAs). The server's identity is authenticated using its digital certificate, and optionally, the client's identity can also be authenticated using a client certificate.

4. **Forward Secrecy**: TLS supports forward secrecy, which ensures that even if the long-term keys used for the TLS session are compromised, the encryption keys used for the session cannot be derived from the compromised keys. This is achieved through the use of ephemeral keys, which are generated for each session and are not stored long-term.

These security goals collectively ensure that the communication between the client and the server is secure, private, and reliable.

## Earlier part 3

## Question C (4 points)

The TLS Handshake Protocol has cipher suite negotiation as a feature. Explain what this feature accomplishes, why it is important, and the mechanism by which it is performed in TLS.

## How to submit

Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 3

## Cipher Suite Negotiation in TLS

The cipher suite negotiation feature in the TLS Handshake Protocol accomplishes several critical objectives:

1. **Agreement on Cryptographic Algorithms**: It allows the client and server to agree on a set of cryptographic algorithms to be used for the secure communication. This includes the key exchange algorithm, bulk encryption algorithm, and hash function.
2. **Interoperability**: It ensures that the client and server can communicate securely even if they support different sets of cryptographic algorithms. By negotiating a common cipher suite, they can establish a secure session.
3. **Security**: It enables the selection of the most secure cryptographic algorithms available to both parties, ensuring that the communication is protected against potential attacks.

The mechanism by which cipher suite negotiation is performed in TLS involves the following steps:

1. **ClientHello**: The client sends a ClientHello message to the server, which includes a list of supported cipher suites, along with other information such as the client's random value and supported compression methods.
2. **ServerHello**: The server responds with a ServerHello message, which includes the server's chosen cipher suite from the list provided by the client, along with the server's random value and the selected compression method.
3. **Key Exchange**: Depending on the chosen cipher suite, the server may send additional messages such as a Server Key Exchange message to facilitate the key exchange process.
4. **Change Cipher Spec**: After the cipher suite and keys have been negotiated, the client and server exchange Change Cipher Spec messages to indicate that subsequent messages will be encrypted using the agreed-upon cipher suite and keys.
5. **Finished**: The client and server exchange Finished messages, which are encrypted and include a hash of the previous handshake messages. This step completes the handshake and establishes a secure session using the negotiated cipher suite.

By following this mechanism, TLS ensures that the client and server can securely negotiate and establish a secure communication session using the most appropriate cryptographic algorithms available to both parties.
