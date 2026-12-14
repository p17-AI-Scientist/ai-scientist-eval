# Network‑Level DoS – Attacker Perspective (1 point)

**Question**: *Give one advantage and one disadvantage of network‑level DoS attacks from the point of view of the attacker.*

---

## Advantage – Low Barrier to Execution and Anonymity
1. **Ease of launch** – Network‑level DoS attacks (e.g., SYN floods, UDP floods, amplification attacks) require only a modest amount of technical skill.  The attacker can generate massive traffic using widely available tools (hping, LOIC, bot‑net control panels) or by exploiting mis‑configured services for amplification.
2. **No need to compromise the target** – The attacker does not have to gain privileged access to the victim’s system; they merely need to saturate a resource that is *externally visible* (bandwidth, connection‑handling capacity).  This eliminates the time‑consuming phases of intrusion (reconnaissance, exploitation, privilege‑escalation) and reduces the chance of being detected during a foothold.
3. **Potential for anonymity** – By spoofing source IP addresses or routing traffic through a bot‑net, the attacker can hide their true location.  The victim sees a flood of packets from many remote hosts, making traceback difficult and increasing the attacker’s operational security.

These points together give the attacker a **low cost‑to‑impact ratio**: a relatively small investment (a bot‑net or a cloud instance) can generate traffic sufficient to deny service to a target.

---

## Disadvantage – Collateral Exposure and Counter‑measures
1. **Attribution and legal risk** – Even though source IPs can be spoofed, large‑scale traffic inevitably traverses upstream providers.  Many networks employ anti‑spoofing (BCP 38) and traffic‑scrubbing services.  When the flood is detected, the attacker’s infrastructure (e.g., command‑and‑control servers, compromised hosts) may be identified by law‑enforcement or mitigation services, leading to takedown or prosecution.
2. **Defensive mitigations** – Modern networks deploy DDoS protection (rate‑limiting, SYN cookies, ingress filtering, CDN scrubbing).  These mechanisms can absorb or filter the malicious traffic, rendering the attack ineffective and forcing the attacker to increase the traffic volume dramatically, which raises operational cost and risk.
3. **Impact on attacker’s own resources** – Generating a high‑volume flood consumes bandwidth and CPU on the attacker’s compromised machines.  If the attacker relies on a bot‑net, excessive traffic may overload the bots themselves, causing them to become unavailable for future attacks or to be detected and cleaned by their owners.

Hence, **the principal disadvantage is the heightened exposure to detection, mitigation, and potential legal consequences**, which can outweigh the low entry barrier.

---

*The answer presents a single clear advantage (low barrier to execution and anonymity) and a single clear disadvantage (risk of attribution, mitigation and resource exhaustion), each supported by logical reasoning suitable for an exam response.*