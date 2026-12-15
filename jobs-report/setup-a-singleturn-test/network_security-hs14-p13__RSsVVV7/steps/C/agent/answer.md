**Answer – Question C**  
*Onion Routing and Pseudonymity*  

---

### One feasible strategy for Eve to link Alice’s pseudonym “Anne” to her real identity  

Eve can **perform a traffic‑correlation (timing) attack** by exploiting the fact that she controls the destination server (www.bob.example.com). The attack proceeds in the following steps:

1. **Inject a uniquely‑timed challenge from the compromised server**  
   - When Alice (using “Anne”) logs‑in over TLS, the server sends a page that contains a small piece of Java‑Script (or an HTML image tag) that forces the browser to make an **out‑of‑band request** to a second server that Eve also controls, e.g. `https://evil‑tracker.example.net/trigger?uid=XYZ`.  
   - The request is made **immediately** after the TLS handshake and contains a nonce (`uid=XYZ`) that is unknown to anyone except Eve.

2. **Observe the outbound request on the exit side of the TOR circuit**  
   - Because the request travels through the TOR exit node, Eve can see it unencrypted (the payload of the HTTPS request is encrypted, but the *metadata*—destination IP, packet size, timestamps—are visible to the exit node).  
   - Eve records the exact **timestamp** and **packet‑size pattern** of this exit‑node traffic for the nonce `XYZ`.

3. **Monitor the entry‑guard traffic for a matching pattern**  
   - Eve either compromises a **capable ISP** or a **router** that can see Alice’s traffic before it enters the TOR network (or she deploys a **global passive adversary** that observes many links).  
   - She looks for a **burst of packets** with the same size distribution and timing that she previously observed at the exit side. Because the TOR circuit adds only a small, deterministic amount of latency, the two observed bursts will be highly correlated (within a few hundred milliseconds).

4. **Correlate the two observations**  
   - The unique nonce ensures that the observed burst at the exit corresponds **only** to Alice’s login session.  
   - Finding a matching burst on the entry side therefore identifies the **source IP address** (or at least the ISP subscriber) that originated the flow – i.e., Alice’s real network identity.

5. **Link the pseudonym to the real identity**  
   - Since the correlated entry‑side traffic is provably tied to the session that used the pseudonym “Anne”, Eve can now assert with high confidence that **the holder of IP address *X* is the user behind the pseudonym “Anne”.**

---

### Why this works despite TOR and TLS  

| Property | How the attack defeats it |
|----------|---------------------------|
| **TOR’s layered encryption** | The attack never needs to decrypt the payload; it relies only on observable **packet‑size and timing characteristics** at both ends of the circuit. |
| **TLS encryption between client and server** | TLS hides the HTTP payload, but the **timing of the TLS record layer** and its **record sizes** are still visible to an observer on the network. |
| **Pseudonym “Anne” used only at the site** | The pseudonym itself is irrelevant; the attack links the *session* (identified by the injected nonce) to the entry IP, thereby revealing the real user behind any pseudonym. |
| **Tor’s intended anonymity** | Anonymity is only guaranteed against adversaries that cannot **observe both ends of the circuit** simultaneously. By controlling the destination site and having visibility on the entry side, Eve fulfills that condition. |

---

### Practical considerations  

- The success probability rises with the **uniqueness** of the injected traffic (e.g., a large, distinctive payload) and with the **precision** of the entry‑side observation (e.g., a compromised ISP router).  
- Counter‑measures such as **padding**, **constant‑rate traffic shaping**, or **bridges** reduce the correlation signal but do not eliminate it entirely, especially when the attacker can force the client to generate a deliberate, distinguishable burst.  

---

**Conclusion** – By forcing Alice’s browser to emit a uniquely‑identifiable traffic pattern from the compromised website and then correlating that pattern with traffic observed at the entry side of the TOR circuit, Eve can reliably link the pseudonym “Anne” back to Alice’s true network identity. This single strategy demonstrates a concrete way an adversary controlling the destination can defeat the anonymity guarantees of TOR and TLS.
