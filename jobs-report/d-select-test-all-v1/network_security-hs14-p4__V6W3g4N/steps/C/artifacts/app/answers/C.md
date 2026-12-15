# Answer: Why SSH Login Fails

## Root Cause

**Rule 2 only accepts SSH connections with `--state NEW`, but there is no rule accepting `ESTABLISHED` or `RELATED` traffic on port 22.** Consequently, while the initial TCP SYN packet of the SSH connection is accepted, all subsequent packets of the connection are silently dropped by rule 8.

## Detailed Packet Flow Analysis

Consider the TCP three-way handshake between the SSH client at `129.132.254.12` and the server on `eth0`:

### Packet 1: SYN (client → server)

- **Direction:** INPUT chain (packet arrives at the server)
- **Properties:** `proto=tcp`, `iface=eth0`, `src=129.132.254.12`, `dport=22`, `state=NEW`
- **Match:**
  - Rule 1 (`lo`): no match (interface is `eth0`)
  - Rule 2: **MATCH** — protocol `tcp`, interface `eth0`, source `129.132.254.12 ∈ 129.132.0.0/16`, destination port `22`, state `NEW` → **ACCEPT**
- **Result:** The SYN packet is accepted.

### Packet 2: SYN-ACK (server → client)

- **Direction:** OUTPUT chain (packet leaves the server)
- Rule 9 (`-A OUTPUT -i eth0 -j ACCEPT`) handles this. The rule is technically questionable (using `-i` instead of `-o` on the OUTPUT chain), but it would still accept the packet. Regardless, this is not the source of the problem.
- **Result:** The SYN-ACK goes out normally.

### Packet 3: ACK (client → server) — **THE FAILURE POINT**

- **Direction:** INPUT chain
- **Properties:** `proto=tcp`, `iface=eth0`, `src=129.132.254.12`, `dport=22`, `state=ESTABLISHED`
- **Match:**
  - Rule 1: no match (not loopback)
  - Rule 2: **NO MATCH** — the rule requires `--state NEW`, but this packet has state `ESTABLISHED`
  - Rules 3–4: no match (wrong destination port; SSH uses port 22, not 80 or 443)
  - Rules 5–6: no match (wrong protocol; these match UDP, not TCP)
  - Rule 7: no match (wrong protocol; this matches ICMP)
  - Rule 8: **MATCH** — all remaining INPUT packets on `eth0` are **DROPPED**
- **Result:** The ACK packet is silently dropped.

### Consequence

Because the ACK completing the three-way handshake is never delivered to the kernel's TCP stack, the connection is never established. The server's TCP stack never creates an entry in its connection tracking table for this session. Even if the connection were somehow established, **all subsequent data packets** (including SSH authentication exchanges and session traffic) would also be dropped by rule 8, because no rule accepts `ESTABLISHED` or `RELATED` connections on port 22.

## Summary

The administrator can log in via SSH *only* if the firewall also permits packets belonging to already-established connections. A properly configured rule to fix this would be:

```
-A INPUT -i eth0 -p tcp --dport 22 -m state --state ESTABLISHED,RELATED -j ACCEPT
```

This would accept return traffic for established SSH sessions (and any other established/related connections) on port 22, allowing the full TCP handshake and subsequent data transfer to proceed.
