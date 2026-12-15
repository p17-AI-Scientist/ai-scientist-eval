# Question C – Scapy (1 point)

**Task**: State the purpose of the *scapy* tool in the lab and give a concise description of how it works.

---

## Purpose of Scapy in the lab
In this network‑security laboratory the students needed a way to **craft arbitrary network packets** and observe the firewall’s reaction in real time.  Scapy provides exactly that capability; it is used to:
1. **Generate custom‑crafted packets** (e.g., TCP SYNs with forged source addresses, malformed headers, or packets with specific IPSec payloads).
2. **Send those packets** from a LAN host toward the firewall or the protected web server.
3. **Capture and analyse the replies** (or the lack thereof) to verify whether the firewall rules, IPSec SA, or the web‑application protections are functioning as intended.

Thus, Scapy is the laboratory’s *packet‑generation and sniffing* utility that allows the attacker‑role host to test the firewall’s behaviour beyond what a standard scanner such as nmap can do.

---

## Mechanism (brief)
Scapy is a **Python‑based library** that exposes the full OSI‑layer packet structures as Python objects.  The typical workflow is:
1. **Construct** a packet by stacking protocol layers, e.g.
   ```python
   pkt = IP(dst="A.B.C.D")/TCP(dport=23, flags="S")
   ```
   Each layer (IP, TCP, UDP, ICMP, …) can be customized field‑by‑field.
2. **Transmit** the packet with `send()`, `sendp()` (Layer‑2) or `sr()/sr1()` for request/response interactions.
3. **Listen** for replies using the same call (`sr/sr1` returns a tuple of (answered, unanswered) packets) or a separate `sniff()` call.
4. **Analyse** the captured packets using Scapy’s matching and inspection utilities, e.g., checking the TCP flag of a response to decide whether a port is *open*, *filtered*, etc.

Because the library works directly with raw sockets, it bypasses the operating‑system’s normal TCP/IP stack, allowing the user to send malformed or non‑standard packets that typical applications cannot generate.  This capability is essential for probing firewall rule sets, testing IPSec negotiation, or reproducing attack vectors in a controlled lab environment.

---

## Summary
- **Scapy** is employed in the lab to create, send, and capture bespoke network packets for probing the firewall and IPSec configuration.
- Its mechanism consists of Python objects representing protocol layers, raw‑socket transmission functions (`send`, `sr`, `sniff`), and a powerful inspection API that together enable fine‑grained, programmatic network testing.
