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

## Earlier part 2

## Question B (4 points)

Describe at a high level the operations of the TLS Handshake and TLS Record Protocols, and explain how they relate to one another.

## How to submit

Write your complete answer to `/app/answers/B.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 2

## TLS Handshake Protocol

The TLS Handshake Protocol is responsible for establishing a secure session between the client and the server. It involves several steps:

1. **ClientHello**: The client sends a ClientHello message to the server, which includes information about the client's supported cipher suites, compression methods, and a random value.
2. **ServerHello**: The server responds with a ServerHello message, which includes the server's chosen cipher suite, compression method, and a random value.
3. **Server Key Exchange**: If necessary, the server sends a Server Key Exchange message, which includes the server's public key or other key exchange parameters.
4. **Certificate Request**: The server may request the client's certificate by sending a Certificate Request message.
5. **Server Hello Done**: The server sends a Server Hello Done message to indicate that it has finished its part of the handshake.
6. **Client Key Exchange**: The client sends a Client Key Exchange message, which includes the pre-master secret or other key exchange parameters.
7. **Certificate Verification**: If the server requested the client's certificate, the client sends a Certificate Verification message to prove possession of the private key.
8. **Change Cipher Spec**: The client and server exchange Change Cipher Spec messages to indicate that subsequent messages will be encrypted.
9. **Finished**: The client and server exchange Finished messages, which are encrypted and include a hash of the previous handshake messages. This step completes the handshake and establishes a secure session.

## TLS Record Protocol

The TLS Record Protocol is responsible for the actual transmission of data over the secure session established by the TLS Handshake Protocol. It involves the following steps:

1. **Fragmentation**: The data to be transmitted is divided into fragments of manageable size.
2. **Compression**: The fragments are compressed to reduce the amount of data to be transmitted.
3. **Encryption**: The compressed fragments are encrypted using the symmetric encryption keys negotiated during the TLS handshake.
4. **Message Authentication Code (MAC) Calculation**: A MAC is calculated for the encrypted fragments to ensure data integrity.
5. **Transmission**: The encrypted fragments and the MAC are transmitted to the recipient.
6. **Reception**: The recipient receives the encrypted fragments and the MAC.
7. **MAC Verification**: The recipient verifies the MAC to ensure data integrity.
8. **Decryption**: The encrypted fragments are decrypted using the symmetric encryption keys.
9. **Decompression**: The decrypted fragments are decompressed.
10. **Reassembly**: The decompressed fragments are reassembled into the original data.

## Relationship Between TLS Handshake and TLS Record Protocols

The TLS Handshake and TLS Record Protocols are closely related. The TLS Handshake Protocol establishes the secure session, including the negotiation of encryption keys and other parameters, while the TLS Record Protocol uses these parameters to transmit data securely over the established session. The handshake protocol sets up the necessary security parameters, and the record protocol uses these parameters to ensure the confidentiality, integrity, and authenticity of the transmitted data.
