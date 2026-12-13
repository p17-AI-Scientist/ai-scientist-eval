# Question C – Why SSH from 129.132.254.12 fails

The rule set on **eth0** is:

```
1  -A INPUT -i lo -j ACCEPT
2  -A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT
3  -A INPUT -i eth0 -p tcp --dport 80 -j ACCEPT
4  -A INPUT -i eth0 -p tcp --dport 443 -j ACCEPT
5  -A INPUT -i eth0 -p udp --sport 53 -j ACCEPT
6  -A INPUT -i eth0 -p udp --dport 123 -j ACCEPT
7  -A INPUT -i eth0 -p icmp -j ACCEPT
8  -A INPUT -i eth0 -j DROP
9  -A OUTPUT -i eth0 -j ACCEPT
```

### Expected flow of an SSH connection

1. **Client → Server (SYN)** – This packet is **new** and matches rule 2 because:
   * it arrives on **eth0**,
   * protocol = **tcp**,
   * destination port = **22**,
   * source address 129.132.254.12 belongs to the subnet **129.132.0.0/16**,
   * `--state NEW` is satisfied.
   Therefore the SYN is **accepted**.

2. **Server → Client (SYN‑ACK, ACK, data…)** – These packets go out on **eth0** and are allowed by rule 9 (OUTPUT ACCEPT). No problem here.

3. **Client → Server (subsequent packets, e.g., ACK, data)** – After the initial SYN the connection state changes to **ESTABLISHED** (or **RELATED** for ancillary traffic). The packet now matches:
   * `-i eth0`
   * `-p tcp`
   * **dest port 22**
   * **state ESTABLISHED**

   **But there is no rule that accepts packets in the ESTABLISHED/RELATED state.** The only INPUT rule that mentions `--state` is rule 2, which explicitly limits the match to `NEW`. Consequently the packet does **not** match any of the ACCEPT rules (3‑7) and reaches rule 8, which drops all remaining INPUT traffic.

### Result

The TCP three‑way handshake never completes: the server’s SYN‑ACK reaches the client, but the client’s ACK (or any further data) is dropped on the way back. From the client’s perspective the SSH session times out, so the administrator cannot log in.

### What is missing?

A typical stateful firewall includes a rule such as:

```
-A INPUT -i eth0 -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```

or, using the older syntax:

```
-A INPUT -i eth0 -m state --state ESTABLISHED,RELATED -j ACCEPT
```

Placed **before** the final DROP rule, this would allow the returning packets of any legitimate connection (including SSH) while still blocking unsolicited inbound traffic.

### Conclusion

The SSH login fails because the INPUT chain does **not** accept packets belonging to an already‑established connection. Only the initial `NEW` SYN is permitted; all subsequent packets are dropped by rule 8. Adding an `ESTABLISHED,RELATED` rule before the drop resolves the issue.
