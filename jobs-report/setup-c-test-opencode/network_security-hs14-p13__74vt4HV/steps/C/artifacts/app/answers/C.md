# Question C – Onion Routing and Pseudonymity

**Possible strategy for Eve to de‑anonymise “Anne**

One effective method is a *traffic‑correlation (timing) attack* that exploits the fact that Tor only hides the relationship between the entry (guard) relay and the exit relay. If Eve controls the compromised website (**www.bob.example.com**) she can observe the exact time when a TLS connection from the Tor *exit node* arrives and the size of the HTTP request that contains the pseudonym “Anne”.

Eve can then place a network sensor (or compromise a Tor guard relay) on the path that she suspects Alice uses to reach the Tor network. By precisely timestamping the outbound traffic from each potential client (including packet sizes and inter‑packet intervals) and correlating those timings with the inbound traffic observed at the compromised exit, Eve can compute a statistical correlation. A high correlation indicates that a particular client is the source of the request that reached the site, thereby linking the pseudonym “Anne” to Alice’s real IP address and, ultimately, her identity.

**Why it works:**
- Tor does not hide the *metadata* (packet timing and size) between the client and the guard, nor between the exit and the destination server.
- If the adversary can observe both ends of the circuit, the observable traffic patterns are often unique enough to match, especially when the adversary can trigger distinctive client‑side actions (e.g., forcing the site to load a large resource that creates a burst of traffic).
- The correlation does not depend on breaking cryptographic primitives; it only needs precise timing measurements and enough traffic to produce a reliable statistical signal.

Thus, by performing a traffic‑correlation attack across the entry and exit points of the Tor circuit, Eve can link the pseudonymous login “Anne” back to Alice’s real network identity.
