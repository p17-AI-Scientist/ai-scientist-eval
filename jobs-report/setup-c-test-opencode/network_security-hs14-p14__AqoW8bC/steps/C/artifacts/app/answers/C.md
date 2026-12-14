# Question C – Scapy tool (1 point)

**What is the *scapy* tool used for in the lab, and how does it work?**

---

### Purpose in the lab
*Scapy* is a Python‑based packet‑crafting and network‑analysis library.  In the lab it is used to:
1. **Generate custom packets** (e.g., TCP SYN, ICMP Echo, ARP requests) to test the firewall rules and IPSec tunnels.
2. **Send and receive those packets programmatically**, allowing the student to script attacks such as port‑scan, SYN‑flood, or replay attacks against the firewall.
3. **Inspect the raw layers of received packets**, which helps to verify that the firewall is manipulating or dropping traffic as expected.

Thus, Scapy acts as a flexible, programmable network traffic generator and analyser, complementing tools like *nmap* which are more black‑box.

---

### Mechanism
1. **Packet construction** – Scapy provides Python classes for each protocol layer (Ethernet, IP, TCP, UDP, ICMP, …).  Instances are stacked using the `/` operator, e.g.:
   ```python
   pkt = IP(dst="A.B.C.D")/TCP(dport=23, flags="S")
   ```
   This creates a raw TCP SYN packet destined for the web server.
2. **Sending** – The `send()` (L3) or `sendp()` (L2) functions place the packet on the network interface.  Scapy builds the binary representation, computes checksums, and injects it via raw sockets.
3. **Receiving** – Functions such as `sniff()` capture packets that match a filter, returning Scapy’s packet objects.  The user can then access any field (`pkt[IP].src`, `pkt[TCP].flags`, …).
4. **Automation** – Because everything is ordinary Python code, loops, conditionals, and timing can be used to automate scans, generate payload variations, or replay captured traffic.

By combining construction, transmission, and inspection, Scapy lets the student directly observe the effect of firewall rules and IPSec policies, making it ideal for the hands‑on security lab.

---

**Conclusion**
- *Scapy* is a programmable packet‑crafting and sniffing tool used in the lab to generate custom traffic, test firewall/IPSec behaviour, and analyse the resulting packets.
- Its mechanism relies on Python objects that represent protocol layers, which are stacked, serialized, sent via raw sockets, and optionally captured again for inspection.
