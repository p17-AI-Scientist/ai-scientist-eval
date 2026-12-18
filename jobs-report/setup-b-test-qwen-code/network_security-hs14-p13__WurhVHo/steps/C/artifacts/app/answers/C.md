# Question C: Onion Routing and Pseudonymity (2 points)

**Possible adversarial strategy**

Eve, who has compromised the server *www.bob.example.com*, can attempt to link the pseudonym *"Anne"* to Alice’s real identity by performing a **traffic‑correlation (timing) attack** between the entry guard of the Tor circuit and the HTTP/TLS request that arrives at the compromised server.

1. **Observation at the server** – When Alice accesses the site, the server receives a TLS handshake that contains the *Server Name Indication* (SNI) for `www.bob.example.com` and the HTTP request header `Host: www.bob.example.com`. The request also contains the authentication credential (the pseudonym "Anne"). Because Eve controls the server, she can log the exact timestamp of the TLS handshake and the subsequent HTTP request, and she can also record the size and pattern of the encrypted traffic.

2. **Control of the entry guard** – Eve cannot directly observe Alice’s traffic inside the Tor network, but she can **run a malicious Tor relay** (or compromise an existing entry guard) that Alice might use. If Eve can obtain enough of the entry‑node traffic, she can record the timestamps and packet sizes of the inbound encrypted stream coming from Alice.

3. **Correlation** – By matching the timing, packet‑size sequence, and overall traffic volume of the observed entry‑node flow with the traffic observed at the web server, Eve can infer with non‑negligible probability that the two flows belong to the same user. Once a match is established, Eve knows that the IP address that originated the flow at the entry guard is Alice’s real network address.

4. **Linking to the pseudonym** – Because the server logs associate the pseudonym "Anne" with the correlated flow, the identified IP address (or upstream ISP subscriber) can be tied to the pseudonym, thus revealing Alice’s real identity.

**Why the attack works**
- Tor provides low‑latency anonymity, which makes traffic patterns observable; timing correlation is a well‑known attack against low‑latency onion routing.
- TLS protects the payload but not the metadata (packet size, timing) that can be correlated.
- By controlling the destination server, Eve can obtain a precise ground‑truth timeline for the connection, which is essential for correlation.

**Counter‑measures** (for completeness, though not required by the question) include using high‑latency mixes, padding traffic, employing Tor bridges to hide entry‑guard selection, and limiting the amount of information revealed during authentication (e.g., using anonymous credentials instead of a static pseudonym).

---

*Thus, a traffic‑correlation attack that matches the timing and size of packets observed at a compromised entry relay with those logged at the compromised website allows Eve to link the pseudonym "Anne" back to Alice’s real IP address and, consequently, her real identity.*