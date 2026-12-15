# Question C: Onion Routing and Pseudonymity

## Strategy: Traffic Correlation (Timing / Volume Analysis) Attack

### The Setup

Alice connects to www.bob.example.com through the TOR network, which builds a multi-layered encrypted circuit of at least three nodes:

```
Alice → [Guard Node] → [Middle Node] → [Exit Node] → www.bob.example.com (Eve's server)
```

Eve controls www.bob.example.com. After TLS termination at the server, she can observe:
- **Content**: the full HTTP request, including the pseudonym "Anne"
- **Timing**: precise arrival times of packets and their sizes
- **Metadata**: the exit node's IP address, connection timestamps, and traffic volume

### The Attack Strategy

Eve can perform a **traffic correlation attack** by correlating the observed traffic at the server (exit side) with traffic observed at another point on the circuit — most plausibly near Alice's location (e.g., at her Internet Service Provider, or at the TOR guard node, if Eve can additionally compromise or persuade an accomplice to monitor it).

#### Step-by-step:

1. **Collect fingerprint on the exit side.** Eve records the timing, packet sizes, and connection patterns of the traffic flowing from the exit node to her server. Because TOR encrypts only in layers and decrypts at each hop, the exit node sees the same plaintext (after TLS termination) and its timing/volume as what Alice sent into the TOR entry point — modulo the circuit's fixed circuit-level latencies.

2. **Observe the entry side.** If Eve can monitor traffic entering the TOR network (e.g., by compromising the guard node, or by monitoring Alice's local network or ISP), she captures the encrypted traffic patterns leaving Alice's machine.

3. **Correlate timing and volume.** Even though the traffic is encrypted end-to-end (TLS) and tunneled through TOR's layered encryption, the **timing and size of packet bursts** are preserved across the circuit. TOR does not add significant padding or timing distortion to thwart these attacks. By matching:
   - The precise timestamps of packet arrivals/departures
   - The byte sizes of successive packets or bursts
   - The connection duration
   
   …Eve can statistically determine that the flow at the entry point (Alice's real IP) corresponds to the flow at the exit point (the pseudonymous connection to her server).

4. **Link pseudonym to identity.** Once Eve correlates Alice's real IP with the exit-side traffic, she knows that the HTTP requests coming from that circuit carry the pseudonym "Anne." She thus links "Anne" to Alice.

### Why This Works Despite TLS and Onion Routing

- **TLS protects the content**, but not the timing, packet sizes, or the fact that a connection exists.
- **TOR protects against individual node observation** — no single node on the circuit knows both the source and destination simultaneously. But TOR was explicitly designed with the traffic correlation attack in mind, and **it does not provide provable resistance** to it.
- If the adversary controls (or can monitor) the entry guard and the exit node (or any two nodes with visibility into the same traffic flow), the attack succeeds with high confidence.

### Alternative / Complementary Strategies

If Eve cannot observe entry-side traffic directly, she can augment her server-side data:

- **Client-side browser fingerprinting**: Serve JavaScript that collects detailed fingerprints (canvas hash, WebGL renderer, font list, screen resolution, timezone, installed plugins) and exfiltrates them to Eve. These fingerprints can then be matched against real-world identities from other data sources.
- **TLS fingerprinting**: Use JA3/JA4 and other TLS handshake fingerprints, which differ per browser/OS combination, to create a distinctive profile of Alice.
- **Cross-site tracking**: Convince Alice to also visit another site under Eve's control, enabling cross-site cookie or fingerprint correlation with systems that know her real identity.

### Conclusion

The most fundamental and academically canonical strategy is the **traffic correlation attack**: Eve monitors traffic at the exit (her server) and correlates timing/volume patterns with traffic observed at the entry point (Alice's real connection), thereby linking the pseudonym "Anne" to Alice's true identity.
