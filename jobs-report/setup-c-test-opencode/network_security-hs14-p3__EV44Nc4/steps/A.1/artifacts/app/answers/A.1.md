The content of the Skype call is encrypted twice:

1. **Transport Layer Security (TLS)**: Skype uses TLS to encrypt the communication between Alice and Bob. This encryption happens at the **application layer**.

2. **Virtual Private Network (VPN) Encryption**: Alice is connected to her corporate VPN using tunnel-mode IPsec. This encryption happens at the **network layer**. The entire Skype call, including the TLS-encrypted data, is encapsulated within the IPsec tunnel, providing an additional layer of encryption.

So, the content of the Skype call is encrypted at two layers: the application layer (TLS) and the network layer (IPsec).