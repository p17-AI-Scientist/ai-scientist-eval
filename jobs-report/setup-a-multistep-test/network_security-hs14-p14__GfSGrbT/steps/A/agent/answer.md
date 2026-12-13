## A – iptables rule to block traffic to port 23 on the web server  

**Goal**  
Prevent any packet that is destined for TCP port 23 (telnet) on the web server whose IP address is `A.B.C.D` from reaching that host, while leaving all other traffic untouched.

**Assumptions**  

| Item | Reasoning |
|------|-----------|
| The firewall is a **router** between the LAN and the Internet, i.e. packets to the web server traverse the **`FORWARD`** chain. | In the lab the firewall forwards traffic from the internal LAN to the server; therefore the rule must be placed in the `FORWARD` chain, not `INPUT` or `OUTPUT`. |
| The default policy of the `FORWARD` chain is to **accept** packets (or at least other legitimate traffic is allowed). | Otherwise no additional rule would be necessary to allow the rest of the traffic. |
| Only **TCP** traffic on destination port **23** must be blocked. | Telnet uses TCP port 23; UDP is not relevant for telnet. |
| The rule should be **positioned before any generic ACCEPT rule** that would otherwise allow the packet. | iptables evaluates rules sequentially; a DROP rule placed after an ACCEPT rule would never be reached. |

**iptables command**  

```bash
iptables -A FORWARD -p tcp -d A.B.C.D --dport 23 -j DROP
```

**Explanation of each flag**

| Flag | Meaning |
|------|---------|
| `-A FORWARD` | Append the rule to the `FORWARD` chain, which processes packets that are being routed through the firewall. |
| `-p tcp`      | Restricts the rule to the TCP protocol (telnet uses TCP). |
| `-d A.B.C.D`  | Matches only packets whose destination IP address is the web server. |
| `--dport 23`  | Matches only packets whose destination port is 23 (telnet). |
| `-j DROP`     | The target action – silently discard the matching packet, preventing it from reaching the server. |

**Why this rule satisfies the requirement**

1. **Scope** – It is limited to **one** destination IP (`A.B.C.D`) and **one** port (`23`), so no other services on the server are affected.
2. **Direction** – By using the `FORWARD` chain, it intercepts traffic *in transit* through the firewall, which is precisely how the LAN‑to‑server traffic flows in the lab topology.
3. **Protocol specificity** – Limiting to `-p tcp` avoids inadvertently dropping non‑TCP packets that might be part of other protocols using port 23 (none are expected).
4. **Action** – `DROP` (instead of `REJECT`) follows the usual “stealth” security posture for unused services: the sender receives no response, making the service appear filtered or non‑existent.

**Verification**  

After inserting the rule, the following checks confirm its effect:

```bash
# List the rule to see it in place
iptables -L FORWARD -n -v | grep A.B.C.D

# Attempt a telnet connection from a LAN host
telnet A.B.C.D 23   # should time‑out / be refused with no reply
```

If the rule appears in the output and the telnet attempt never establishes a session, the rule is correctly blocking the traffic.
