# Question C: Onion Routing and Pseudonymity (2 points)

## Deanonymization Strategy: End-to-End Traffic Correlation Attack

Eve, having compromised the web server www.bob.example.com, can deanonymize Alice (the real identity behind the pseudonym "Anne") by performing an **end-to-end traffic correlation attack**.

### How the Attack Works

Tor routes Alice's traffic through a circuit of at least three relays: an **entry guard**, middle relays, and an **exit node**. The exit node forwards Alice's decrypted traffic to www.bob.example.com. Because Eve controls the server, she sits at one end of Alice's Tor circuit.

Eve can execute this attack by first deploying or collaborating to gain visibility at the **other end** — Alice's entry guard:

1. **Deploy a malicious guard node (or collude with an observer):** Alice selects a permanent guard node when first using Tor, and keeps it for weeks or months. Eve can operate a Tor relay designed to be selected as a guard node (e.g., by hosting it with high uptime and bandwidth). Over time, a significant fraction of Tor users — including Alice — will select it as their entry guard, revealing their real IP address to Eve at the entry point.

2. **Record entry-side traffic:** Eve monitors the volume and timing of packets flowing into her guard node. Since all Tor traffic between Alice and the guard is encrypted (as part of the Tor circuit), Eve sees only ciphertext — but she knows exactly *who* is behind it (the IP address of the guard node's direct neighbor, which is Alice or her ISP).

3. **Record exit-side traffic:** Simultaneously, since Eve controls www.bob.example.com, she records the precise timestamps, packet sizes, and traffic patterns of all connections arriving from the Tor exit nodes. She can identify which traffic is destined for bob.example.com (by server port and hostname).

4. **Correlate entry and exit traffic:** Eve matches the two traffic streams by comparing packet arrival times and volume patterns. Tor's fixed-size cells (512 bytes) and the relatively small number of concurrent circuits mean that timing correlations are statistically significant. By matching the bursts of traffic from Alice's entry guard to the bursts arriving at bob.example.com, Eve can infer which circuit belongs to Alice.

5. **Link pseudonym to identity:** Once the circuit is linked, Eve knows that Alice is the user behind the Tor circuit that authenticated to bob.example.com as "Anne." Even though the pseudonym itself is encrypted in the TLS layer, Eve already knows Alice's real identity from observing the guard node traffic; the correlation simply confirms that Alice and "Anne" are the same person.

### Why This Attack Is Effective

- **Guard node permanence:** Tor's design keeps guard nodes stable for months, giving Eve plenty of time to observe and correlate traffic from the same entry point.
- **Limited exit diversity:** Each Tor circuit uses exactly one exit node to reach a given destination. Traffic to bob.example.com from any circuit that uses Eve's guarded entry will pass through a single exit node, making the exit-side traffic observable and attributable.
- **Statistical distinguishability:** Website traffic is not uniform — pages load in bursts (e.g., an HTML document followed by CSS, JS, images). These temporal patterns create identifiable traces that survive the cell padding and encryption within Tor, making correlation feasible.
- **Passive nature:** The attack requires no active modification of the Tor protocol and evades most Tor defenses (cell padding helps but does not fully eliminate correlation, especially for long-lived circuits).

### Why Other Defenses Do Not Prevent This

- **TLS encryption** only protects content between the exit node and the server. It does not hide *when* traffic enters the Tor network at the guard node.
- **Using a unique pseudonym per site** only thwarts cross-site correlation by the server operator. It does nothing against a network-level correlation attack.
- **Cell padding** attempts to uniformize cell sizes but does not eliminate timing correlations for real website traffic patterns, especially over long-lived circuits.

### Alternative/Complementary Strategies

As a secondary or supplementary approach, Eve could employ:

- **TLS fingerprinting (JA3/JA4):** The TLS ClientHello sent to the exit node contains a fingerprint of the TLS stack and browser configuration. While this does not directly reveal Alice's identity, it creates a persistent unique marker that could be correlated across visits to bob.example.com over time, reinforcing the correlation evidence.

- **Behavioral analysis:** If "Anne" consistently visits bob.example.com at the same time of day, Eve can further narrow the candidate circuits by observing periodic traffic patterns at the guard node.

The fundamental vulnerability is that **Tor protects against passive network eavesdropping on the middle of the circuit, but not against an adversary who can observe traffic at both the entry and exit ends simultaneously.**
