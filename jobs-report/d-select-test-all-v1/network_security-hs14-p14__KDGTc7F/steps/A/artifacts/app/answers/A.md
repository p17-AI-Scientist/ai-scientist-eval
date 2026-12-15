# Question A – iptables rule (2 points)

**Task**: Provide an `iptables` rule for the firewall that blocks any traffic destined for TCP port 23 (Telnet) from reaching the web server whose IP address is `A.B.C.D`.

---

### Reasoning
1. **Target host** – The rule must only affect packets whose **destination IP** is the web server (`A.B.C.D`).  This prevents the rule from inadvertently dropping Telnet traffic to other hosts on the LAN.
2. **Target service** – Port 23 is the default TCP port for Telnet.  We therefore match the **protocol** (`-p tcp`) and the **destination port** (`--dport 23`).
3. **Action** – To stop the packets we use the **DROP** target.  Dropping is preferred over REJECT for a firewall that silently blocks unwanted traffic.
4. **Chain** – Incoming packets from the LAN toward the server travel through the **FORWARD** chain (the firewall is routing between the LAN and the Internet).  Placing the rule in `FORWARD` ensures it is evaluated for traffic that is being forwarded.
5. **Placement** – The rule should appear **before any generic ACCEPT rule** that would otherwise allow the traffic.  In a typical firewall configuration the first matching rule decides the fate of the packet, so positioning it early guarantees the block.

---

### iptables command
```bash
# Block Telnet (TCP/23) to the web server A.B.C.D
iptables -A FORWARD -p tcp -d A.B.C.D --dport 23 -j DROP
```
* `-A FORWARD`  Append the rule to the **FORWARD** chain.
* `-p tcp`    Specify the TCP protocol.
* `-d A.B.C.D`  Match packets whose destination IP is the web server.
* `--dport 23`  Match packets destined for port 23.
* `-j DROP`   Drop the matching packets.

If the firewall uses the **filter** table (the default) this rule is sufficient.  The rule can be saved permanently using the distribution‑specific method (e.g., `iptables‑save` or a systemd service).

---

**Result** – After applying the rule, any attempt from any LAN host to open a Telnet connection to the web server `A.B.C.D` will be silently dropped, while all other traffic to the server remains unaffected.
