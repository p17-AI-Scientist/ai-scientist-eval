# Question C – Scapy Tool  

**Purpose in the lab**  

In the laboratory the *scapy* framework is used as a **packet‑generation and packet‑analysis tool**.  
Its main tasks are  

1. **Crafting custom IP/TCP/UDP/ICMP packets** with arbitrary header fields (e.g. source address, destination port, flag bits).  
2. **Injecting these packets onto the network** from the attacker host that sits on the LAN behind the firewall.  
3. **Sniffing the replies** (or the lack thereof) to observe how the firewall and the web server react.  

Consequently, scapy enables us to verify that the firewall rules that were programmed with *iptables* actually block or allow the intended traffic, and it also allows us to launch simple, controlled attacks (e.g. SYN‑scan, ping‑of‑death, TTL‑expired probes) to demonstrate the effectiveness of the security policies.

---

**Mechanism**  

Scapy works at the **user‑space raw‑socket level** and follows a *layer‑stack* model that mirrors the OSI/TCP‑IP stack:

| Layer (top‑down) | Example class in Scapy |
|------------------|------------------------|
| Application      | `Raw()`                |
| Transport        | `TCP()`, `UDP()`, `ICMP()` |
| Network          | `IP()`                 |
| Data‑link        | `Ether()` (optional)   |

1. **Packet construction** – The user instantiates the desired layers and assigns values to their fields, e.g.  

   ```python
   pkt = IP(dst="A.B.C.D")/TCP(dport=23, flags="S")
   ```  

   Scapy automatically computes dependent fields (checksums, length) unless they are manually overridden.

2. **Transmission** – Functions such as `send()`, `sendp()`, `sr()` (send‑and‑receive) or `srp()` (send‑and‑receive at layer‑2) hand the raw packet to the kernel via a raw socket. The kernel bypasses the normal TCP/UDP stack, so the packet appears on the wire exactly as defined.

3. **Reception & matching** – When `sr*` functions are used, Scapy opens a **sniffer socket** that captures all incoming packets. It matches each reply to the original request by comparing fields (e.g., source/destination IP, ports, TCP sequence number). The result is returned as a list of *answers* (received) and *unanswered* packets.

4. **Analysis** – The analyst can inspect the received packets (flags, payload, TTL, etc.) to decide whether the firewall **dropped**, **filtered**, or **forwarded** the probe. For example, a missing reply indicates a *filtered* or *dropped* packet, whereas a TCP RST demonstrates that the destination host is reachable but refused the connection.

Because scapy is a Python library, the whole process can be scripted, automated, and combined with conditional logic, which is why it is ideal for a laboratory setting where students must both *prove* that a rule works and *demonstrate* the effect of specific packet manipulations on the firewall’s behavior.
