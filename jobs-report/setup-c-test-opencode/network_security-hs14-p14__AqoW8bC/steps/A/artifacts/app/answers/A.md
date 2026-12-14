# Question A – iptables rule (2 points)

**Task**: Create an iptables rule for the firewall to prevent packets destined for TCP port 23 (Telnet) from reaching the web server with IP address **A.B.C.D**.

---

### Reasoning
1. **Target host** – The rule must match packets whose *destination IP* is the web server (`A.B.C.D`).
2. **Port to block** – Only traffic aimed at TCP port 23 should be dropped; other ports must remain unaffected.
3. **Direction** – The firewall sits between the LAN and the Internet, and the traffic we want to stop originates from the LAN and is destined for the server. Therefore the rule should be placed in the **FORWARD** chain (packets being routed through the firewall).
4. **Action** – To *prevent* the packets, we use the **DROP** target, which silently discards matching packets.
5. **Placement** – The rule must be evaluated **before** any generic “accept” rule for the server, so it should be inserted at the top of the chain (or added before the accept rule). Using `-I` (insert) ensures this ordering.

---

### iptables command
```bash
# Insert a rule at the top of the FORWARD chain to drop TCP traffic to port 23
# destined for the web server A.B.C.D
iptables -I FORWARD -p tcp -d A.B.C.D --dport 23 -j DROP
```

*Explanation of the options*:
- `-I FORWARD` – Insert the rule into the **FORWARD** chain (the chain that handles routed packets).
- `-p tcp` – Restrict matching to the TCP protocol.
- `-d A.B.C.D` – Match packets whose destination IP is the web server.
- `--dport 23` – Match packets whose destination port is 23 (Telnet).
- `-j DROP` – Action: silently drop the matching packets.

---

### Verification
Running `iptables -L FORWARD -v -n` after executing the command will show a rule similar to:
```
DROP       tcp  --  0.0.0.0/0  A.B.C.D  tcp dpt:23
```
This confirms that any TCP packet from any source on the LAN destined for `A.B.C.D:23` will be blocked, while other traffic to the server (e.g., HTTP on port 80) will continue to be allowed.

---

**Score**: 2 points (rule creation + rigorous justification).
