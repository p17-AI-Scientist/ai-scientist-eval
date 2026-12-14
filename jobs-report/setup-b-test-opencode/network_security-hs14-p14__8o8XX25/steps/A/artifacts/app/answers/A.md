# Question A – iptables (2 points)

**Task**: Create an `iptables` rule for the firewall that prevents packets destined for TCP port 23 (the Telnet service) from reaching the web server whose IP address is `A.B.C.D`.

---

## iptables rule
```bash
# Drop any TCP packet whose destination is the web server (A.B.C.D) and
# whose destination port is 23 (Telnet). The rule is placed in the
# `FORWARD` chain because packets are traversing the firewall from the
# internal LAN to the external web‑server network.
iptables -A FORWARD -p tcp -d A.B.C.D --dport 23 -j DROP
```

* `-A FORWARD` – Append the rule to the **FORWARD** chain. traffic that
  passes *through* the firewall (LAN → Internet) is processed here.
* `-p tcp` – Limit the rule to the TCP protocol, which is used by Telnet.
* `-d A.B.C.D` – Match packets whose destination IP address is the
  web‑server.
* `--dport 23` – Match packets whose destination port is 23.
* `-j DROP` – Discard the matching packets silently (no reply is sent).

---

## Reasoning
1. **Scope of the rule** – The firewall sits between the LAN and the
   Internet. Packets from LAN clients destined for the web server are
   forwarded, therefore the **FORWARD** chain is the appropriate place.
2. **Protocol selection** – Telnet operates over TCP, not UDP, so the
   rule must filter `-p tcp`.
3. **Address filtering** – We only want to block traffic to the *specific*
   web server, not all hosts on the Internet. Using `-d A.B.C.D` confines the
   rule to that address.
4. **Port filtering** – `--dport 23` selects the Telnet service. Any other
   ports (e.g., HTTP 80, HTTPS 443) remain unaffected, preserving normal
   web‑service operation.
5. **Action choice** – `DROP` silently discards the packet, which is
   appropriate for a security‑oriented firewall: it prevents a potential
   attacker from learning whether the service is filtered (as would happen
   with `REJECT` that sends an ICMP error).
6. **Rule ordering** – Adding the rule with `-A` (append) places it after
   any existing allow rules. If an earlier rule already **ACCEPT**ed traffic
   to port 23, the new rule would never be reached. In a typical lab
   configuration the default policy is `DROP` and explicit `ACCEPT`
   statements are placed *before* custom filters, so appending is safe.
   If the firewall already contains an `ACCEPT` for `A.B.C.D:23`, the rule
   should instead be inserted before that rule (using `-I`). The exam
   statement does not mention such a rule, so appending suffices.

---

**Result**: With the rule in place, any attempt from a LAN host to open a
Telnet connection to the web server at `A.B.C.D` will be silently dropped by
the firewall, while all other traffic (including HTTP/HTTPS) continues
unimpeded.
