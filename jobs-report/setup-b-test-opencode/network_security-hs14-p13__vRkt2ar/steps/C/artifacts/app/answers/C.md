# Question C: Onion Routing and Pseudonymity (2 points)

**Potential Linking Strategy – Traffic Correlation (Timing/Size Analysis)**

1. **Observation point at the compromised server**
   - Eve controls *www.bob.example.com* and therefore sees every incoming TLS connection, including the *TLS handshake* that contains the Server Name Indication (SNI) for `www.bob.example.com` and the *application‑layer* HTTP request that carries the pseudonym "Anne" (e.g., as a login name, cookie, or HTTP‑Basic header).
   - For each connection Eve records precise timestamps, packet sizes, and direction of traffic (client → server and server → client).

2. **Observation point at the entry guard / ISP**
   - Eve (or a cooperating party) monitors the traffic exiting Alice’s ISP or the first TOR relay (the *entry guard*).  Even without breaking TOR’s encryption, Eve can see the *metadata* of the encrypted TOR cells: the time a packet leaves the client’s network, its length, and the direction.
   - Because TOR pads cells to a fixed size (typically 512 B) the size information is coarse, but the **timing pattern** of a flow is largely preserved.

3. **Correlation attack**
   - Eve compares the observed flow at the entry guard with the flow observed at the destination server.  If a sequence of packets leaving Alice’s ISP at times *t₀, t₁, …* matches (within a small jitter) the sequence arriving at the web server at times *t₀+Δ, t₁+Δ, …* (where Δ is the network latency through the TOR circuit), she can infer that the two flows belong to the same session.
   - The presence of a unique pseudonym "Anne" in the HTTP request further confirms the link: the matched flow contains the authentication of "Anne".

4. **Linking to a real identity**
   - Once Eve has correlated the TOR entry flow to the server flow, she can use the entry‑guard IP address (or the ISP‑level subscriber information) to identify the *real* user, e.g., via ISP logs, a subpoena, or prior surveillance.
   - The pseudonym "Anne" is therefore tied to Alice’s real network identity.

### Why this works despite TOR and TLS
- **TOR** hides payload contents but not the *timing* and *volume* of traffic.  End‑to‑end encryption (TLS) prevents Eve from reading the payload beyond the pseudonym, but the pseudonym is still part of the observable payload at the server.
- **TLS** does not protect against *metadata* leakage; packet timestamps are observable by any observer on the path.
- **Entry‑guard visibility** gives Eve the only point where she can see traffic that is still linked to Alice’s real IP address.

### Counter‑measures (for completeness)
- Use *cover traffic* (padding, constant‑rate sending) to mask timing patterns.
- Employ *multiple entry guards* or *circuit rotation* frequently to reduce the window for correlation.
- Avoid using a *single persistent pseudonym*; change it per session.

**Conclusion:** By performing a traffic‑correlation (timing/size) attack between the entry guard (or ISP) and the compromised web server, Eve can link the pseudonym "Anne" observed on the server to Alice’s real IP address, thereby revealing her true identity.
