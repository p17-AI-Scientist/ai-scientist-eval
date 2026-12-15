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
