# Question C – Why SSH login from 129.132.254.12 fails

## Relevant iptables rules
```
1  -A INPUT -i lo                 -j ACCEPT
2  -A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT
3  -A INPUT -i eth0 -p tcp        --dport 80                     -j ACCEPT
4  -A INPUT -i eth0 -p tcp        --dport 443                    -j ACCEPT
5  -A INPUT -i eth0 -p udp        --sport 53                     -j ACCEPT
6  -A INPUT -i eth0 -p udp        --dport 123                    -j ACCEPT
7  -A INPUT -i eth0 -p icmp                              -j ACCEPT
8  -A INPUT -i eth0                                      -j DROP
9  -A OUTPUT -i eth0                                     -j ACCEPT
```
The server needs to allow the three‑way TCP handshake for SSH (port 22) and then the subsequent data flow.

## What happens when the client initiates a connection
1. **Client → Server (SYN)** – The packet arrives on *eth0*, is TCP, source address 129.132.254.12 (which is inside 129.132.0.0/16), destination port 22, and the connection state is **NEW**.  It matches rule 2 and is accepted.
2. **Server → Client (SYN‑ACK)** – Outbound traffic is covered by rule 9 (`OUTPUT -i eth0 -j ACCEPT`), so the reply is sent without problem.
3. **Client → Server (ACK)** – This packet is part of the same connection, therefore its state is **ESTABLISHED** (or **RELATED**).  The only INPUT rule that mentions state is rule 2, which restricts the match to `--state NEW`.  No rule in the INPUT chain accepts ESTABLISHED/RELATED traffic, so the packet reaches rule 8 and is **dropped**.

Because the ACK (and all subsequent data packets) are dropped, the three‑way handshake never completes and the SSH session cannot be established.

## Core issue
The firewall lacks a generic rule permitting **established** inbound connections, e.g.:
```
-A INPUT -i eth0 -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```
Without it, only the initial SYN is allowed; all later packets are discarded by the final `DROP` rule.

## Conclusion
The administrator cannot log in via SSH from 129.132.254.12 because the iptables policy accepts only **NEW** SSH packets (rule 2) and drops any **ESTABLISHED/RELATED** packets (rule 8). Adding an `ESTABLISHED,RELATED` accept rule before the drop resolves the problem.
