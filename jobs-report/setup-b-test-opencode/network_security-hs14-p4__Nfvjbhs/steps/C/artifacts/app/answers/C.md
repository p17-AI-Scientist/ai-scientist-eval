# Question C: SSH Login Failure

## Root Cause: Missing ESTABLISHED / RELATED Rule

### Analysis of the rule chain

The INPUT chain is evaluated top-down. Let us trace an SSH connection initiated by the client at 129.132.254.12 to the server on port 22.

**Packet 1 — Client SYN (initial handshake)**

| Field | Value |
|---|---|
| Interface | eth0 |
| Protocol | TCP |
| Source IP | 129.132.254.12 (inside 129.132.0.0/16) |
| Destination port | 22 |
| Connection state | **NEW** |

- Rule 2 matches: `--state NEW`, `--dport 22`, `-s 129.132.0.0/16`. **ACCEPTED.**

**Packet 2 — Server SYN-ACK (response)**

This packet is generated locally and traverses the **OUTPUT** chain, not INPUT. Its fate depends on the default OUTPUT policy (assumed to be ACCEPT, since the problem only notes the SSH regression). **Proceeds normally.**

**Packet 3 — Client ACK (completes the three-way handshake)**

| Field | Value |
|---|---|
| Interface | eth0 |
| Protocol | TCP |
| Source IP | 129.132.254.12 |
| Destination port | 22 |
| Connection state | **ESTABLISHED** |

This is the critical packet. The state is now **ESTABLISHED** (the conntrack entry was created by the SYN in Packet 1 and has seen bidirectional traffic), but rule 2 requires `--state NEW`. Therefore rule 2 does **not** match.

The packet continues through the chain:

| Rule | Match? | Action |
|---|---|---|
| 3 (`--dport 80`) | ❌ dport is 22 | — |
| 4 (`--dport 443`) | ❌ dport is 22 | — |
| 5 (`udp --sport 53`) | ❌ protocol is TCP | — |
| 6 (`udp --dport 123`) | ❌ protocol is TCP | — |
| 7 (`icmp`) | ❌ protocol is TCP | — |
| 8 (`-i eth0 -j DROP`) | ✅ matches eth0 | **DROPPED** |

The client's ACK is silently dropped. The TCP three-way handshake never completes, the connection times out, and the SSH login fails immediately.

All subsequent SSH packets (data, encryption handshakes, etc.) are similarly **ESTABLISHED** and would be dropped by rule 8 in the same way.

### Why rule 2 alone is insufficient

Rule 2 is correctly written to restrict SSH access to the 129.132.0.0/16 subnet, but it only accepts the initial SYN packet (`--state NEW`). It does not accept subsequent packets belonging to the already-accepted connection. In iptables, the typical pattern is:

```
-m state --state ESTABLISHED,RELATED -j ACCEPT
```

This rule is conventionally placed near the **top** of the INPUT chain (often as the first non-loopback rule) so that:

1. The return traffic for all established connections (HTTP, HTTPS, NTP responses, DNS responses, and — critically — the rest of the SSH session) is accepted efficiently.
2. Only truly new incoming connections are evaluated against the remaining rules, which apply selective policy (e.g., restricting SSH source IP).

### Where the rule is missing

There is **no ESTABLISHED,RELATED accept rule anywhere** in the INPUT chain. Every rule from 2 through 7 matches only specific protocols, ports, or the initial SYN state. Once a connection is established, there is nothing to match its return traffic except rule 8, which unconditionally drops.

### Corrected configuration

A corrected rule set would insert an ESTABLISHED,RELATED rule early in the chain, for example:

```
1: -A INPUT -i lo -j ACCEPT
2: -A INPUT -i eth0 -m state --state ESTABLISHED,RELATED -j ACCEPT
3: -A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT
4: -A INPUT -i eth0 -p tcp --dport 80 -j ACCEPT
5: -A INPUT -i eth0 -p tcp --dport 443 -j ACCEPT
6: -A INPUT -i eth0 -p udp --sport 53 -j ACCEPT
7: -A INPUT -i eth0 -p udp --dport 123 -j ACCEPT
8: -A INPUT -i eth0 -p icmp -j ACCEPT
9: -A INPUT -i eth0 -j DROP
10: -A OUTPUT -i eth0 -j ACCEPT
```

With rule 2 now accepting all ESTABLISHED and RELATED inbound traffic, the SSH client's ACK and all subsequent SSH packets match this rule and are accepted before reaching the final DROP rule.

### Additional note on the OUTPUT rule

Rule 9 (`-A OUTPUT -i eth0 -j ACCEPT`) uses the `-i` (input interface) flag in the **OUTPUT** chain, which is unusual — locally generated packets do not arrive on an input interface. In practice, this rule often does not match any OUTPUT packets, and the chain's default policy (assumed ACCEPT here) handles them. If the default OUTPUT policy were DROP, this would constitute a second bug that would also prevent SSH (the server could never send back SYN-ACK). Under the standard ACCEPT default, however, it is harmless and not the cause of the observed regression.

### Summary

The administrator cannot log in because **rule 2 only matches the initial SYN packet (`--state NEW`) and there is no ESTABLISHED,RELATED rule to accept the return traffic and the rest of the SSH session.** All subsequent packets are dropped by rule 8, preventing the TCP handshake from completing.
