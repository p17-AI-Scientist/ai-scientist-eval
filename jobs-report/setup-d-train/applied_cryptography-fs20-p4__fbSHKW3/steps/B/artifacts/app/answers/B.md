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