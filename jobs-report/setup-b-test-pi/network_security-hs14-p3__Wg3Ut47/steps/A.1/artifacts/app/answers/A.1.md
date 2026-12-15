The content of the Skype call is encrypted twice:

1. **Transport Layer (TLS/SSL)**: Skype uses end-to-end encryption to secure the call content between Alice and Bob. This encryption occurs at the transport layer, ensuring that the communication is secure from eavesdropping.

2. **Network Layer (IPsec)**: Alice's laptop is connected to her corporate VPN using tunnel-mode IPsec. This encryption occurs at the network layer, encapsulating the Skype call within the IPsec tunnel. The traffic is encrypted as it leaves Alice's laptop and decrypted only when it reaches the corporate VPN server, providing an additional layer of security.

Therefore, Eve, sitting in the coffee shop, sees the Skype call encrypted twice: once by Skype's end-to-end encryption and once by the IPsec tunnel.