

### Strategy: Time-Correlation Traffic Analysis Attack

**Mechanism:**
Eve can exploit the fact that while TOR encrypts traffic between relays and TLS encrypts the payload between the client and the destination, the **packet-level characteristics** (inter-arrival times, packet sizes, and directionality) remain observable at the network boundaries. 

1. **Observation at Destination:** Since Eve compromises `www.bob.example.com`, she has full visibility into the traffic exiting the TOR network and arriving at her server. She records the precise timestamps and sizes of packets sent by the "Anne" client.
2. **Observation at Entry:** If Eve monitors the network traffic entering the TOR entry guard (or has a network vantage point that can see Alice's connection), she captures the upstream traffic.
3. **Correlation:** Eve performs a statistical analysis comparing the flow at the entry node with the flow at the destination. By matching the timing patterns and packet sizes, she calculates a correlation probability. A high correlation indicates that the traffic entering the TOR circuit at Alice's IP is the same traffic exiting to `bob.example.com`.
4. **Active Probing (Optional Optimization):** To increase accuracy in noisy network conditions, Eve can inject distinctive probe packets into the TOR network. These create unique "fingerprints" in the timing streams, making it easier to distinguish Alice's session from background traffic during the correlation phase.

**Rigorous Justification:**
- **TLS Limitations:** TLS ensures confidentiality and integrity of the application data, but it does not hide the transport layer metadata. The adversary observes ciphertext packets of specific sizes arriving at specific intervals.
- **Circuit Stability:** TOR circuits typically persist for a fixed duration (e.g., 10 minutes) or until a stream closes. This window provides a sufficient observation period for statistical significance in a time-correlation attack.
- **Identity Link:** Once the entry IP is linked to the exit traffic, the identity of the client sending the pseudonym "Anne" is revealed, as the entry point corresponds to Alice's real ISP-assigned IP address.

*(Alternative Strategy: **Browser Fingerprinting**. Eve could deploy JavaScript or canvas rendering techniques on `bob.example.com` to extract a unique client fingerprint (e.g., graphics driver details, OS version, font list). If Alice uses the same browser profile on non-TOR connections, Eve can correlate this fingerprint across different sessions to identify her real identity.)*