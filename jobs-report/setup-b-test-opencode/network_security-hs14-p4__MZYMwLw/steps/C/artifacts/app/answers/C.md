# Question C — Why SSH from 129.132.254.12 Fails

## The Problem

The SSH connection from 129.132.254.12 is blocked because **there is no rule in the INPUT chain that accepts ESTABLISHED (or RELATED) return traffic**.

## Tracing the Connection

SSH uses TCP. An established TCP connection involves a bidirectional stream of packets after the initial handshake. Let us trace both directions through the INPUT chain.

### Step 1: Initial SYN from the administrator

The administrator at 129.132.254.12 sends a TCP SYN packet to the server on port 22.

| Rule | Match? | Decision |
|------|--------|----------|
| 1: `-i lo` | ❌ arrives on `eth0` | — |
| 2: `-i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW` | ✅ source IP is in 129.132.0.0/16, port 22, state NEW | **ACCEPT** |

The initial SYN is accepted. The server sends a SYN-ACK back. This part works.

### Step 2: Return traffic of the established connection

After the handshake completes, the administrator sends subsequent packets (ACK, data, etc.) back to the server's ephemeral port. These packets arrive in **ESTABLISHED** state:

| Rule | Match? | Decision |
|------|--------|----------|
| 1: `-i lo` | ❌ arrives on `eth0` | — |
| 2: `--state NEW` | ❌ state is ESTABLISHED, not NEW | — |
| 3: `--dport 80` | ❌ destination port is the ephemeral port (~40000+), not 80 | — |
| 4: `--dport 443` | ❌ destination port is not 443 | — |
| 5: `-p udp --sport 53` | ❌ this is TCP, not UDP | — |
| 6: `-p udp --dport 123` | ❌ this is TCP, not UDP | — |
| 7: `-p icmp` | ❌ this is TCP, not ICMP | — |
| 8: `-i eth0 -j DROP` | ✅ matches all remaining eth0 traffic | **DROP** |

**The ESTABLISHED packets are dropped by rule 8.**

### Secondary issue: Rule 9 is effectively useless

Rule 9 (`-A OUTPUT -i eth0 -j ACCEPT`) is in the OUTPUT chain but uses `-i eth0` (input interface). Locally generated packets do not arrive on any network interface, so this rule effectively never matches. There is no corresponding OUTPUT rule to explicitly permit the server's outbound responses (though the return packets for the SSH connection still need to pass through the INPUT chain first, which is the primary failure).

## Root Cause

The firewall is missing a stateful connection tracking rule at the top of the INPUT chain:

```
-A INPUT -i eth0 -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```

This rule must appear **before** the restrictive DROP rule (and ideally before all other specific ACCEPT rules) to ensure that return traffic for previously allowed outbound connections (and the return halves of bidirectional protocols) is accepted.

## Conclusion

Although rule 2 correctly permits *new* SSH connections from the 129.132.0.0/16 network, the absence of an ESTABLISHED/RELATED accept rule causes the firewall to drop all subsequent packets of the connection after the initial SYN. The connection can never complete beyond the first packet, making SSH login impossible.
