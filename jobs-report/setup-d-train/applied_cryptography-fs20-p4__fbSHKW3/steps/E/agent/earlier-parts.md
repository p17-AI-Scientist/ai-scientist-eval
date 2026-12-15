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

## Earlier part 4

## Question D (4 points)

TLS in versions prior to TLS 1.3 supports EXPORT cipher suites, for example TLS_RSA_EXPORT_WITH_RC4_40_MD5. What dangers do such cipher suites entail?

## How to submit

Write your complete answer to `/app/answers/D.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 4

## Dangers of EXPORT Cipher Suites in TLS Prior to 1.3

The EXPORT cipher suites in TLS versions prior to 1.3, such as `TLS_RSA_EXPORT_WITH_RC4_40_MD5`, pose several significant security risks:

1. **Weak Encryption**: These cipher suites use weak encryption algorithms, such as 40-bit RC4, which are vulnerable to brute-force attacks. The reduced key size makes it feasible for attackers to decrypt the communication by trying all possible keys.

2. **Vulnerability to Attacks**: The use of weak hash functions like MD5 in these cipher suites makes them susceptible to various cryptographic attacks. MD5 is known to be vulnerable to collision attacks, which can compromise the integrity of the communication.

3. **Backdoor Access**: The EXPORT cipher suites were originally designed to comply with export regulations that restricted the export of strong encryption technologies. However, this design choice inadvertently created a backdoor that could be exploited by attackers to gain unauthorized access to the communication.

4. **Lack of Forward Secrecy**: These cipher suites do not support forward secrecy, meaning that if the long-term keys are compromised, the encryption keys used for the session can be derived from the compromised keys. This compromises the confidentiality of past communications.

5. **Compatibility Issues**: While modern systems have largely phased out support for EXPORT cipher suites, their presence in older systems can create compatibility issues. This can lead to the use of weak cipher suites in legacy systems, further compromising security.

In summary, the use of EXPORT cipher suites in TLS prior to 1.3 entails significant security risks, including weak encryption, vulnerability to attacks, backdoor access, lack of forward secrecy, and compatibility issues. These risks make such cipher suites unsuitable for secure communication in modern environments.
