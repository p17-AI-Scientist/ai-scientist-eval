

### Answer to Question A.2

**Advantage:**
**Secure Access to Internal Resources (Confidentiality and Authentication)**
The primary advantage of this arrangement is that it allows Alice to securely access corporate resources, such as her internal email server, from an untrusted public network. By establishing an IPsec tunnel, Alice creates a secure channel that authenticates her identity and encrypts the traffic between her laptop and the corporate VPN gateway. This ensures confidentiality against local eavesdroppers like Eve. Furthermore, the arrangement provides a **defense-in-depth** strategy: even if the link-layer security (WPA) is compromised or bypassed, the Network Layer encryption (IPsec) continues to protect the data payload.

**Disadvantage:**
**Performance Overhead and Latency**
The arrangement introduces significant computational and network overhead due to the stacking of protocols.
1.  **Encapsulation Overhead:** IPsec in tunnel mode encapsulates the original IP packet, adding an additional IP header and an ESP trailer. This increases the total packet size, which can lead to fragmentation and higher bandwidth consumption.
2.  **Processing Overhead:** The traffic must be encrypted and decapsulated at multiple layers (Data Link/WPA and Network/IPsec). This requires substantial CPU resources on both Alice's laptop and the corporate VPN gateway.
For latency-sensitive applications like VoIP (Skype), this added processing delay and packet expansion can result in increased latency and jitter, potentially degrading the quality of the call.