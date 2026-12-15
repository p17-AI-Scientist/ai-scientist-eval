# Answer to Question C: Firewalls (3 points)

**Why the administrator cannot log in via SSH from 129.132.254.12**

---

### 1. Inspection of the iptables INPUT chain

| # | Rule (simplified)                                               | Action   |
|---|------------------------------------------------------------------|----------|
| 1 | `-i lo -j ACCEPT`                                                 | accept loopback traffic
| 2 | `-i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT` | accept **new** TCP connections to port 22 **only** from the 129.132.0.0/16 network
| 3 | `-i eth0 -p tcp --dport 80 -j ACCEPT`                            | accept HTTP
| 4 | `-i eth0 -p tcp --dport 443 -j ACCEPT`                           | accept HTTPS
| 5 | `-i eth0 -p udp --sport 53 -j ACCEPT`                            | accept DNS replies
| 6 | `-i eth0 -p udp --dport 123 -j ACCEPT`                           | accept NTP queries
| 7 | `-i eth0 -p icmp -j ACCEPT`                                      | accept ping / other ICMP
| 8 | `-i eth0 -j DROP`                                                | **drop everything else** arriving on *eth0*
| 9 | `-o eth0 -j ACCEPT` (OUTPUT chain)                               | all outbound traffic is allowed

### 2. What happens when the administrator initiates an SSH session?

1. **SYN (client → server)**
   * Source IP: `129.132.254.12` (belongs to `129.132.0.0/16`).
   * Destination port: **22**.
   * Connection state in conntrack: **NEW**.
   * The packet matches rule 2 and is **accepted**.
2. **SYN‑ACK (server → client)**
   * Outbound traffic, handled by the OUTPUT chain, which accepts everything (rule 9).  No problem.
3. **ACK (client → server)** – the second packet of the same TCP session.
   * At this point the conntrack state is **ESTABLISHED** (the connection is no longer *NEW*).
   * The packet **does not** match rule 2 because the rule explicitly requires `--state NEW`.
   * It also does not match any of the other INPUT rules (3‑7) because those are specific to HTTP, HTTPS, DNS, NTP, or ICMP.
   * Consequently the packet reaches rule 8, which **drops** it.
4. Because the server never receives the ACK, the three‑way handshake never completes and the SSH login fails.

### 3. Core reason

The firewall permits **only the first SYN packet** of a new SSH connection.  Subsequent packets belonging to the same connection (state *ESTABLISHED* or *RELATED*) are not covered by any ACCEPT rule and are therefore dropped by the generic DROP rule.

### 4. How to fix it (for completeness)

Add a rule before the final DROP that accepts traffic belonging to already‑established connections, e.g.:

```bash
-A INPUT -i eth0 -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```

With this rule in place the ACK (and all later data packets) would be allowed, and SSH would work.

---

**Conclusion:**
The administrator cannot log in because rule 2 restricts SSH to *NEW* connections only, while the firewall lacks a rule to accept the *ESTABLISHED* packets that are required to complete the TCP handshake. The generic DROP rule therefore discards those packets, breaking SSH connectivity.
