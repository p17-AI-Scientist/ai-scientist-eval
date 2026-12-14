# Question C: Onion Routing and Pseudonymity

## Strategy: End-to-End Traffic Correlation Attack

Eve, having compromised the web server `www.bob.example.com`, can perform a **global traffic-correlation (timing) attack** to deanonymize Alice. This is one of the most well-studied and effective deanonymization strategies against Tor.

## How It Works

Tor's onion routing provides **three layers of encryption** and routes Alice's traffic through three randomly selected nodes:

1. **Entry (Guard) Node** — knows Alice's real IP address but cannot see the final destination or content (still encrypted inside the onion layers).
2. **Middle Node** — knows neither the origin nor the destination.
3. **Exit Node** — knows the final destination (`www.bob.example.com`) and the unencrypted content, but **not** Alice's real IP address.

This three-hop design is meant to ensure that no single node can link the source to the destination. However, if Eve compromises the **exit node** (in this case, `www.bob.example.com` is the final destination, so she effectively sees the decrypted traffic at the very end), and she can **observe network traffic on both sides** of the Tor circuit, she can break the anonymity.

### Steps of the Attack

1. **Timestamp packets at the server**: Since Eve controls `www.bob.example.com`, she records the precise arrival time of each packet from Alice's TLS session. She can measure packet sizes, inter-arrival times, and session durations.

2. **Monitor traffic at the entry node**: Eve needs to observe (or influence) traffic entering the Tor network. If she controls or compromises the entry guard node, or if she performs a **network-level eavesdropping attack** (e.g., by compromising an ISP or operating a malicious exit node in a correlated network path), she can record the timing of packets being injected into the Tor circuit.

3. **Correlate timing patterns**: Eve compares the two traffic streams — input traffic at the entry node and output traffic at the compromised server. Since Tor does **not** use significant traffic padding or constant-rate dummy traffic (it preserves the size and timing characteristics of the original HTTP/TLS traffic), the correlation between input and output packets is statistically detectable.

4. **Statistical matching**: Using cross-correlation techniques (e.g., comparing inter-arrival time distributions, packet size patterns, or burst patterns), Eve identifies which input flow at the entry node corresponds to which output flow at the server. A sufficiently strong temporal correlation reveals that the IP address at the entry node (Alice's real IP) is the same session observed at `www.bob.example.com`.

### Why TLS Does Not Prevent This

Alice always uses TLS, which encrypts the content of her communication between the exit node and the server. However, TLS **does not**:

- Mask the **volume** of traffic (packet sizes are visible).
- Mask the **timing** of packets (inter-arrival times are visible).
- Mask the **duration** of the session (session start and end times are visible).

Since Eve controls the server, she sees the decrypted HTTP response and the TLS handshake timing. The correlation is performed at the **network layer** on observable metadata that TLS does not hide.

### Formal Argument

Let $I_1, I_2, \ldots, I_m$ be the inter-arrival times of packets at the entry node, and $O_1, O_2, \ldots, O_n$ be the inter-arrival times at the exit (server). If Alice's session is the true flow, then:

$$\text{correlation}(I, O) \gg \text{correlation}(I, O')$$

for any other session $O'$ from a different user. As the volume of traffic increases, the statistical significance of this correlation grows, making the link harder to miss.

## Conclusion

Even with end-to-end TLS and Tor's onion routing, a compromised server that can observe or correlate traffic at both the entry and exit points of a circuit can deanonymize users through **traffic timing correlation**. This is a fundamental limitation of Tor: it protects against a single passive observer on either end, but fails against a **global passive adversary** who can monitor both ends of the circuit simultaneously.
