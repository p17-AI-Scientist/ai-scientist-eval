**/app/answers/A.md**

```markdown
# Question A – iptables rule to block TCP port 23 to the web server

## 1. Situation analysis  

* The firewall is a **Linux router** that forwards traffic between the internal LAN (where the attacking host resides) and the DMZ where the web server lives.  
* The web server’s IP address is **A.B.C.D**.  
* We have to **prevent any packet destined for TCP port 23 (Telnet)** from reaching that host, irrespective of the source address.  
* The rule must be evaluated **before any generic ACCEPT rule** for forwarded traffic, otherwise the packet could be allowed through.

## 2. Choice of chain  

Since the firewall is forwarding packets, the appropriate chain is **`FORWARD`** (the `INPUT` chain would only catch traffic addressed to the firewall itself, which is not the case here).

## 3. Desired action  

We want to **drop** the offending packets silently, i.e. without generating an ICMP error. This is achieved with the target **`DROP`**. (If a more explicit refusal is required, `REJECT --reject-with tcp-reset` could be used, but the problem statement only asks for “prevent”, so `DROP` is sufficient.)

## 4. Complete iptables rule  

```bash
iptables -A FORWARD -p tcp -d A.B.C.D --dport 23 -j DROP
```

### Explanation of each option  

| Option | Meaning |
|--------|---------|
| `-A FORWARD` | Append the rule to the *FORWARD* chain – packets that are being routed through the firewall. |
| `-p tcp`     | Restrict the rule to the TCP protocol (Telnet uses TCP). |
| `-d A.B.C.D` | Match only packets whose **destination IP** is the web server. |
| `--dport 23` | Match only packets whose **destination port** is 23 (the Telnet service). |
| `-j DROP`    | Action – silently discard the packet, preventing it from reaching the server. |

## 5. Placement recommendation  

The rule should be placed **above any generic “allow LAN → DMZ” rule** (e.g. a rule that accepts all `-p tcp -d A.B.C.D -j ACCEPT`). In practice, insert it early in the FORWARD chain:

```bash
iptables -I FORWARD 1 -p tcp -d A.B.C.D --dport 23 -j DROP
```

Using `-I … 1` inserts it as the first rule, guaranteeing that Telnet traffic is blocked before any later accept rules are processed.

---

**Conclusion:**  
The iptables statement `iptables -A FORWARD -p tcp -d A.B.C.D --dport 23 -j DROP` (or equivalently inserted at the top of the chain) fulfills the requirement to prevent any packets destined for port 23 from reaching the web server at `A.B.C.D`.
