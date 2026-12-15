# Question C: Onion Routing and Pseudonymity

**Possible link‑age strategy – End‑to‑End traffic correlation (a.k.a. Global passive adversary attack)**

1. **Observation points**
   - Eve, having compromised `www.bob.example.com`, can record every TLS connection that arrives at the hidden service: timestamps, packet sizes, and the TLS handshake details (cipher suites, client‑hello fingerprint, etc.).
   - As a network‑level adversary (or by compromising a large number of Tor relays, including the *entry guard* that Alice uses), Eve can also observe the traffic that leaves Alice’s ISP and enters the Tor network.

2. **Correlation principle**
   - Tor provides anonymity only as long as an adversary cannot link the *entry* of a circuit to its *exit* (or, for a hidden service, to the *introduction* point).  If Eve can observe both sides, she can compute a statistical correlation between the timing and volume patterns of the inbound flow (Alice → entry guard) and the outbound flow (entry guard → `www.bob.example.com`).
   - Because Alice always uses the same pseudonym "Anne" when authenticating, every TLS session to the site carries the same HTTP `Authorization` header (or login cookie).  Thus, once Eve has identified which inbound flow corresponds to the “Anne” session, she can associate that flow with Alice’s external IP address.

3. **Concrete steps**
   1. **Collect a fingerprint** of the TLS handshake from the server side (client‑hello length, extensions, TLS version, cipher suite list).  Many browsers and Tor‑bundled clients have a relatively distinctive fingerprint that does not change across sessions.
   2. **Monitor the Tor entry guard traffic** (e.g., by compromising the guard or by a powerful passive adversary that can sniff at the ISP).  Look for a client‑hello with the same fingerprint and matching packet‑size/time pattern as the server‑side observation.
   3. **Use timing correlation** – measure inter‑packet gaps and burst sizes.  Even with Tor’s padding, traffic bursts caused by a user’s request and the server’s response often retain enough variability to be matched with high confidence.
   4. **Link the pseudonym** – once the matching entry flow is found, Eve learns the source IP address (or at least the ISP subscriber) that originated the request.  That IP can be correlated with other identifying information (e.g., ISP logs, login records) to reveal Alice’s real identity.

4. **Why the attack works despite TLS**
   - TLS encrypts the payload, but not the *metadata* (packet sizes, timing, and handshake parameters).  The handshake itself is visible before the encryption of the application data, and the size of the encrypted records mirrors the size of the original HTTP request/response.  Therefore, traffic‑analysis does not need to decrypt the content; it only needs to match patterns.

5. **Mitigations**
   - Use different entry guards for different pseudonyms, enable *Tor’s built‑in* circuit padding (though it is not perfect), and vary the user‑agent/TLS fingerprint across sessions.  However, a determined global passive adversary can still succeed if they control enough observation points.

**Conclusion**: By performing an end‑to‑end traffic‑correlation attack—observing the TLS handshake fingerprint and timing/size patterns at both the compromised website and the point where Alice enters the Tor network—Eve can link the pseudonym "Anne" to Alice’s real IP address and thus her true identity.
