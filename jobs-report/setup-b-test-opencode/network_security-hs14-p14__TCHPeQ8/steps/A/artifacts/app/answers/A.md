# Answer A – iptables rule to block port 23 traffic to the web server

**Requirement**:  Prevent any packet whose destination port is **23 (telnet)** from reaching the web server located at IP address **A.B.C.D**.  The rule must be placed on the firewall that connects the internal LAN to the Internet.

---

## iptables rule
```bash
iptables -A FORWARD -d A.B.C.D -p tcp --dport 23 -j DROP
```

---

## Reasoning
1. **Chain selection – `FORWARD`**
   - The firewall acts as a router between the LAN (where the attacking host resides) and the external network that contains the web server.  Packets that traverse the firewall from one interface to another are processed in the **`FORWARD`** chain.  Using the `INPUT` or `OUTPUT` chains would only affect traffic destined to or originating from the firewall itself, which is not what we want.

2. **Destination address – `-d A.B.C.D`**
   - The `-d` flag restricts the rule to packets whose **final destination IP** is the web server.  This ensures that other hosts on the LAN are unaffected; only traffic aimed at the server `A.B.C.D` is examined.

3. **Protocol – `-p tcp`**
   - Port 23 is defined for the **TCP** protocol (the standard Telnet service).  Specifying `-p tcp` narrows the rule to TCP packets, avoiding unnecessary matches on UDP or other protocols that may use the same port number for unrelated services.

4. **Destination port – `--dport 23`**
   - `--dport 23` matches packets whose **TCP destination port** is 23.  This directly corresponds to the task of blocking Telnet traffic.

5. **Target – `-j DROP`**
   - The `DROP` target discards matching packets silently.  This prevents the client from receiving any response, which is appropriate for a security‑oriented block.  An alternative would be `REJECT` (which would send an ICMP error), but `DROP` is the most common choice for hiding the existence of the service.

6. **Rule ordering**
   - The rule is appended (`-A`) to the end of the `FORWARD` chain.  In a typical firewall configuration, explicit allow rules precede generic accept rules, and a final default policy of `DROP` may be present.  Adding this rule ensures that **any** attempt to reach port 23 on the web server is dropped **before** a later generic `ACCEPT` rule could permit it.

7. **Persistency**
   - To make the rule survive a reboot, it should be saved using the distribution’s firewall‑persistence mechanism (e.g., `iptables‑save > /etc/iptables/rules.v4` on Debian‑based systems) or added to a startup script.  The exam question only asks for the rule itself, so persistence is mentioned here for completeness.

---

### Final statement
The single iptables command shown above satisfies the specification: it blocks **all TCP packets** directed to **port 23** on the given web server IP, without affecting other traffic.
