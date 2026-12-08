

**Advantage: Defense in Depth and Secure Corporate Network Integration**

The arrangement provides layered security (defense in depth) while securely extending the corporate network perimeter. Even if the local WPA implementation is weakened, cracked, or bypassed by an attacker on the untrusted coffee shop network, the tunnel-mode IPsec VPN guarantees that the inner packets remain confidential and integrity-protected. Furthermore, the IPsec tunnel seamlessly routes all traffic through the corporate gateway, allowing Alice to access internal corporate resources without exposing them to the public internet. This also ensures that all communications are subject to corporate security policies, logging, and filtering before they exit to the external network.

**Disadvantage: Performance Overhead, Latency, and MTU Fragmentation**

Encrypting and encapsulating traffic at multiple layers (Data Link via WPA and Network via IPsec) introduces significant protocol overhead and processing cost. Each packet must undergo sequential encryption/decryption at both the wireless interface and the IPsec tunnel endpoint, consuming additional CPU resources. Moreover, multi-layer encapsulation adds substantial headers (MAC, ESP, inner IP, UDP), reducing effective throughput. For real-time applications like VoIP (Skype), the added processing latency and jitter can noticeably degrade call quality. Finally, the increased packet size raises the risk of exceeding the path MTU, triggering fragmentation or requiring Path MTU Discovery, which further complicates routing and can lead to packet loss.