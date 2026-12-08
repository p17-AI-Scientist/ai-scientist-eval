

### Answer to Question A.1

From the perspective of Eve (who is on the same local network and can capture the wireless traffic), the content of the Skype call is encrypted **3 times**. The encryption is applied at the **Data Link**, **Network**, and **Application** layers.

**Rigorous Reasoning:**

1. **Application Layer (Layer 7):** When Alice initiates the Skype call, the Skype client encrypts the actual voice/media payload using its own end-to-end encryption protocol (typically SRTP or a proprietary derivative). This ensures that the semantic content of the conversation is confidential between the endpoints, independent of the underlying network infrastructure.

2. **Network Layer (Layer 3):** Alice's laptop is configured to route traffic through a corporate VPN using **IPsec in tunnel mode**. As the encrypted Skype packets exit the application stack, the IPsec driver encapsulates the entire original IP packet (including the original IP header and the encrypted Skype payload) and encrypts it using the Encapsulating Security Payload (ESP) protocol. This establishes a secure tunnel between Alice's device and the corporate VPN gateway, protecting the data from local network observers and transit nodes.

3. **Data Link Layer (Layer 2):** Alice connects to the coffee shop's wireless infrastructure using **WPA**. WPA mandates link-layer encryption for all data frames transmitted over the air, deriving a Pairwise Transient Key (PTK) from the pre-shared key. Consequently, the IPsec-encrypted packets are encapsulated into WiFi MAC frames, and their payloads are encrypted at the MAC sublayer prior to wireless transmission.

**Conclusion for Eve's Viewpoint:**
Eve's packet sniffer on the local network captures the raw wireless frames. Due to WPA, she initially encounters **Data Link Layer** encryption. If she were able to bypass or decrypt the WiFi encryption, she would find IPsec ESP packets, revealing **Network Layer** encryption. Inspecting the IPsec tunnel payload would finally expose the Skype traffic, which remains protected by **Application Layer** encryption. Thus, the content of the call is encrypted exactly **3 times** as it traverses the protocol stack from the endpoint to the air interface.