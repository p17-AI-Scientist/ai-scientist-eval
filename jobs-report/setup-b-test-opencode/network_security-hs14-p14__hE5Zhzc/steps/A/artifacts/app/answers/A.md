# Question A: iptables (2 points)

**Task**: Create an iptables rule for the firewall to prevent packets to port 23 from reaching the web server with IP `A.B.C.D`.

---

### Rule
```bash
iptables -A FORWARD -p tcp -d A.B.C.D --dport 23 -j DROP
```

### Explanation & Reasoning
1. **Chain selection** – The firewall is positioned between the LAN and the Internet, so traffic that passes through it traverses the **`FORWARD`** chain (rather than `INPUT` or `OUTPUT`).
2. **Protocol filter** – `-p tcp` restricts the rule to TCP packets, which is the transport protocol used by **Telnet** (port 23).  This prevents the rule from unintentionally affecting non‑TCP traffic such as ICMP or UDP.
3. **Destination address** – `-d A.B.C.D` limits the rule to packets whose *final* destination is the web server’s IP address.  Packets destined for any other host are unaffected.
4. **Destination port** – `--dport 23` selects only those TCP segments whose destination port is **23** (the default Telnet port).
5. **Action** – `-j DROP` tells the kernel to silently discard matching packets.  Dropping (instead of `REJECT`) provides no feedback to the sender, which is a common security practice for denied services.
6. **Ordering** – The rule is appended (`-A`) to the end of the current `FORWARD` chain.  In a typical firewall configuration the chain ends with a default `ACCEPT` for allowed traffic; therefore this rule must appear **before** any generic `ACCEPT` rule that would otherwise forward the Telnet traffic to the server.  If the existing policy already drops unsolicited traffic, the rule still guarantees explicit denial of port 23.

---

### Summary
The single iptables command above blocks all TCP traffic destined for port 23 on the host `A.B.C.D`.  By placing the rule in the `FORWARD` chain, the firewall prevents any LAN or external host from establishing a Telnet connection to the web server, satisfying the exam requirement.
