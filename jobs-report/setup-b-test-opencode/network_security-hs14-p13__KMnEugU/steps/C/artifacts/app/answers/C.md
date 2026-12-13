# Question C: Onion Routing and Pseudonymity (2 points)

## Strategy: End-to-End Traffic Correlation Attack

### Setup

From the scenario:

- Alice connects to www.bob.example.com through a TOR circuit consisting of at least three relays: an **entry guard** (first hop), one or more **middle relays**, and an **exit node** (last hop).
- The exit node terminates the TOR circuit and establishes a TLS connection to www.bob.example.com.
- Eve controls www.bob.example.com (the server) and therefore can observe all decrypted TLS traffic arriving from the exit node, including the pseudonym "Anne", exact timestamps, session duration, request patterns, and per-packet traffic characteristics.
- The pseudonym "Anne" is scoped to www.bob.example.com only and is not used elsewhere, so Eve cannot link it to other accounts.

### The Attack

Eve can perform a **timing-based end-to-end traffic correlation attack** to link Alice's pseudonym "Anne" back to her real identity. The attack proceeds in two phases:

#### Phase 1 — Logging at the compromised server

Eve records, for every connection to her server:

- The precise arrival timestamps of each packet (or burst of packets) arriving from the exit node.
- The volume (byte size) of each packet or flow.
- The start and end time of each TLS session.
- Any application-layer data that can help identify the user (e.g., the pseudonym "Anne", URLs accessed, session cookies).

Since Eve controls the server, she sees the full plaintext application data after TLS termination — she knows that user "Anne" was active during specific time windows with specific traffic patterns.

#### Phase 2 — Correlation at the entry point

Eve needs to find traffic matching her logged patterns at the **entry guard** of the TOR circuit. She can do this in one of several ways:

- **Passive global monitoring**: If Eve operates as a passive global network adversary (or collaborates with an ISP), she can monitor traffic entering the TOR network at known guard nodes. Because a TOR circuit is fixed for its lifetime (typically 10 minutes), Eve simply needs to observe which IP address sends traffic into the guard node at exactly the same time windows during which she sees corresponding traffic arriving from the exit node to her server.

- **Guard node compromise**: If Eve can compromise (or legally compel disclosure from) a known guard node, she can directly observe which internal IP address initiated the circuit.

- **Targeted ISP observation**: If Eve has a suspect list of users she wants to identify, she can monitor the traffic leaving those users' ISPs. When she sees a flow matching her server-side traffic patterns (timing, volume, duration), she has identified the user.

### Why This Works

A TOR circuit establishes a point-to-point encrypted tunnel between a single entry node and a single exit node. While no single relay (nor a compromised exit node / destination server acting alone) can link the entry to the exit, an adversary who can observe traffic at **both ends** of the circuit can correlate them using statistical matching of:

- **Timing**: Packet inter-arrival times are preserved through the circuit (modulo small queueing delays).
- **Volume**: The byte sizes of packets in each direction are largely preserved.
- **Duration**: A session on the server maps to a session entering the TOR circuit.

Given enough traffic patterns, the probability of a false match drops exponentially. With only one active user (Alice) during a given time window at a given entry point, Eve can identify her with very high confidence.

### Why Alice's Defenses Fail Here

1. **Pseudonymity (using "Anne")** is irrelevant to TOR-level anonymity. The TOR circuit already conceals Alice's IP address from bob.example.com — the server sees only the exit node's IP. The pseudonym "Anne" is an application-layer credential that does not help with network-level identification. The question of linking "Anne" to Alice is a **traffic analysis problem**, not a credential problem.

2. **TLS encryption** protects the content between the exit node and the server, but since Eve *controls* the server, the TLS layer is terminated at her machine and provides no protection against her observations. She sees the full decrypted traffic.

3. **TOR's circuit rotation** mitigates long-term correlation, but circuits typically last ~10 minutes. If Eve observes Alice during that window, the link is already established.

### Conclusion

The fundamental vulnerability exploited by this strategy is that **TOR provides anonymity against passive adversaries who observe only part of the circuit**. An adversary with visibility at both the entry and exit points can perform end-to-end traffic correlation, breaking the anonymity of even a scoped pseudonym. This is why threat models for TOR consider a global passive network observer (or a partially compromised network) the primary threat to anonymity.
