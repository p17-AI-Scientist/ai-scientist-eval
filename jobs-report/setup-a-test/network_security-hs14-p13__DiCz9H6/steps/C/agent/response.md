

### Strategy: Traffic Correlation Attack

Eve can perform a **traffic correlation attack** to deanonymize Alice. Although TOR encrypts the content of the communication, it does not hide the timing and volume of the traffic flowing through the network.

**Execution of the Strategy:**
1. **Monitoring at the Exit:** Since Eve controls `www.bob.example.com`, she can log the precise timestamps and sizes of all packets received from the client identifying as "Anne".
2. **Monitoring at the Entry/Exit:** Eve (assuming she has network monitoring capabilities, such as being an ISP or having compromised a router) monitors the traffic entering the TOR network from Alice's IP address and the traffic leaving the TOR exit node towards `www.bob.example.com`.
3. **Correlation:** By comparing the traffic patterns (burst sizes and timing) observed at the entry point with those observed at the exit point, Eve can statistically deduce that the traffic flow originating from Alice corresponds to the traffic flow received by her server. This allows her to link the pseudonym "Anne" to Alice's real IP address and, consequently, her real identity.

**Alternative Strategy: Browser Fingerprinting**
Eve can also attempt to deanonymize Alice via **browser fingerprinting**. She analyzes the unique characteristics of the TLS handshake (e.g., the JA3 hash) or HTTP headers sent by the client. Browsers have distinct configurations that create a unique "fingerprint." If Eve can identify a user with this specific fingerprint on a non-TOR site (where Alice uses her real identity), she can link the pseudonym "Anne" to Alice.