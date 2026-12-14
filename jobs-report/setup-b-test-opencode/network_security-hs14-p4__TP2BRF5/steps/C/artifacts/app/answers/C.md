# Question C (3 points)

**Why can the administrator no longer log in via SSH from `129.132.254.12` after applying the given iptables rules?**

---

### 1. Recap of the relevant rules
| # | Rule (simplified) | Purpose |
|---|-------------------|---------|
|2|`-A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT`|Allow **new** SSH connections from the 129.132.0.0/16 network.|
|8|`-A INPUT -i eth0 -j DROP`|Drop everything else on `eth0` (the default‑deny rule).|
|9|`-A OUTPUT -i eth0 -j ACCEPT`|Allow *all* outbound traffic on `eth0`.

All other INPUT rules accept traffic for HTTP/HTTPS, DNS replies, NTP, ICMP, etc., but **there is no rule that accepts inbound packets belonging to an already‑established connection** (i.e. packets with `state ESTABLISHED` or `RELATED`).

### 2. How the TCP three‑way handshake works
1. **Client → Server**: `SYN` (state = **NEW**) – matches rule 2, therefore is accepted.
2. **Server → Client**: `SYN‑ACK` – this is *outbound* traffic, so it is allowed by rule 9.
3. **Client → Server**: `ACK` – this packet belongs to the **ESTABLISHED** connection.  Its state is **ESTABLISHED**, **not** NEW.

### 3. What happens to the third packet?
The `ACK` arrives on `eth0` and traverses the **INPUT** chain:
- It does **not** match rule 2 (source address is fine but `--state NEW` does not match).
- It does **not** match any of the other explicit ACCEPT rules (ports 80, 443, etc.).
- Consequently it reaches rule 8, which drops the packet.

Because the server never receives the client’s `ACK`, the TCP handshake never completes, and the SSH session cannot be established.

### 4. General principle – missing *stateful* rule
A typical stateful firewall includes a rule such as:
```bash
-A INPUT -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```
or equivalently using `-m state --state ESTABLISHED,RELATED`.  This rule permits packets that belong to connections that have already been allowed by a prior NEW‑state rule.

The supplied rule set omits this, so **every packet after the initial SYN is dropped** for all services that require a bidirectional flow (SSH, even though the server’s replies are allowed outbound).  The same problem would affect other protocols that need return traffic (e.g., DNS queries sent from the server).  In this specific scenario the missing rule manifests as an inability to log in via SSH.

---

### Conclusion
The administrator cannot SSH from `129.132.254.12` because the firewall lacks a rule permitting inbound packets belonging to an *established* connection.  Only the initial SYN (state NEW) matches rule 2; the subsequent ACK (state ESTABLISHED) is dropped by the default‑deny rule 8, preventing the TCP three‑way handshake from completing.
