# Onion Routing and Pseudonymity – Solution

## Answer: Traffic Correlation (Timing Analysis) Attack

### Strategy

Eve, having compromised the destination server `www.bob.example.com`, can perform a **traffic correlation (timing) attack** against the TOR circuit. By recording the timestamps and packet sizes of requests arriving at her server and correlating them with traffic observed at the entry (guard) node of TOR, she can statistically link the incoming request to Alice's real IP address.

### Step-by-Step Reasoning

1. **What Eve observes at the server level.**
   Since Alice authenticates as "Anne" and uses TLS, Eve sees:
   - The HTTP pseudonym `Anne` (in the clear, in the HTTP request).
   - The TLS-encrypted connection metadata: source IP, port, timestamps, packet sizes, and timing patterns.
   - TLS ensures the *content* of the request remains confidential from Eve, but it does **not** hide packet timing, sizes, or the volume of traffic flowing through the circuit.

2. **How TOR routes the traffic.**
   Alice's connection to `www.bob.example.com` is routed through a TOR circuit consisting of at least three nodes: an entry (guard) node, one or more middle nodes, and an exit node. The entry node knows Alice's real IP address but cannot see the final destination's plaintext (TLS remains encrypted). The exit node knows the destination but not Alice's real IP. The TLS-encrypted traffic traverses the entire circuit and arrives at Eve's server from the exit node.

3. **Performing the correlation.**
   Eve records the exact time and size of every packet arriving at her server from the exit node. Separately, she ensures she can observe (or already does observe) the traffic entering the TOR network at the entry node. This is achievable in several ways:
   - Eve runs a malicious TOR relay (or a set of relays) and monitors the network links attached to it, observing the traffic of a large fraction of circuits.
   - Eve compromises network infrastructure (e.g., routers) on the path between the entry node and the rest of the network, allowing her to see inbound traffic to TOR circuits.
   - Eve runs a malicious entry node; she then observes Alice's real IP at the entry point and correlates the timing of her requests at the server.

   Eve then applies **statistical correlation** between the two traffic streams: if she sees packets of similar sizes arriving at the entry node at approximately the same time that identically-sized packets arrive at her server, and no other circuits are producing similar patterns, she can infer with high confidence that the two observations correspond to the same Alice–server conversation.

4. **Linking pseudonym to real identity.**
   Because Eve already knows that "Anne" is the pseudonym used in this connection (she sees it in the HTTP request to her server), the traffic correlation attack establishes that the real IP address observed at the entry node belongs to the same person who authenticated as "Anne." Eve now knows Alice's real identity linked to the pseudonym.

### Why TLS Does Not Prevent This

TLS encrypts the *payload* of the communication, preventing Eve from reading Alice's browsing activity from the server side. However, a traffic correlation attack exploits only the *metadata* — packet arrival times, inter-arrival times, and packet sizes — which remain observable even through TLS. The attack operates at the network layer, above the TLS encryption layer.

### Conclusion

A traffic correlation attack between the entry point and the exit point of a TOR circuit is a well-known and practical deanonymization strategy. Since Eve controls the destination server, she can record the precise timing and size of incoming requests and match them against traffic observed at the entry node, thereby linking the pseudonym "Anne" to Alice's real IP address and identity.
