**Answer – Question C**

One feasible strategy for Eve is a **traffic‑correlation (timing) attack** against the Tor circuit used by Alice.

---

### How the attack works

1. **Control of the target server** –  
   Eve, as the operator of *www.bob.example.com*, can log precise timestamps (to the millisecond) for every incoming TLS connection that carries the pseudonym “Anne”.

2. **Observation of the entry‑guard side** –  
   If Eve can observe (or compromise) one of the Tor **entry guards** that Alice’s client uses (e.g., by running a malicious relay, by compromising a guard, or by colluding with the ISP that carries the guard’s traffic), she can record the exact times at which packets leave the guard towards the Tor network.

3. **Correlation of traffic patterns** –  
   Tor relays traffic in fixed‑size cells (512 B) and adds a small amount of random padding, but the **inter‑packet timing and burst pattern** remain highly correlated with the original client traffic. By matching the sequence of packet bursts observed at the entry guard with the sequence observed at the exit (the server side), Eve can compute a statistical correlation score for each possible client‑guard pair.

4. **Linking pseudonym to IP address** –  
   The entry‑guard observation yields the **real IP address** of the client that originated the circuit (Alice’s home ISP address). The exit‑side observation is already tied to the pseudonym “Anne” because the HTTP request (including the TLS handshake) contains that identifier (e.g., in a login form or HTTP header). When a high‑confidence correlation is found, Eve can **conclude that the IP address seen at the entry guard belongs to the user who presented the pseudonym “Anne”.**

5. **Result** –  
   Eve has effectively linked the *pseudonymous* identity (“Anne”) to Alice’s *real* network identity (her IP address), thereby de‑anonymising her.

---

### Why the attack is realistic

- **Tor’s design**: Tor provides **network‑level anonymity** but does not hide timing relationships between the entry and exit of a circuit. An adversary who can observe both ends can exploit this leakage.
- **Feasibility of entry‑guard observation**: An attacker can run a large‑scale **Sybil attack** by deploying many entry guards, increasing the probability of being selected as Alice’s guard. Alternatively, national‑level surveillance can tap ISP links that carry traffic from known guard IP ranges.
- **Statistical power**: Prior research (e.g., Murdoch & Danezis, 2005; Hayes & Danezis, 2010) shows that with a modest amount of traffic (a few seconds of interactive browsing) the correlation can succeed with > 90 % confidence.

---

### Counter‑measures (for completeness)

- **Padding & traffic shaping** at the entry and exit relays to reduce timing correlation.
- **Cover traffic** (dummy cells) to obscure bursts.
- **Multipath routing** or using bridges that are harder to enumerate.
- **Browser‑level defenses** (e.g., disabling WebRTC) to avoid additional deanonymising side‑channels.

---

**Thus, by performing a traffic‑correlation attack on the Tor circuit—matching the timing of packets observed at a compromised entry guard with those observed at the compromised destination server—Eve can link the pseudonym “Anne” back to Alice’s true IP address and thereby reveal her real identity.**
