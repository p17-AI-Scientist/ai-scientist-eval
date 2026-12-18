# Question C: Why SSH Login Fails After Applying iptables Rules

## Diagnosis

The administrator can no longer log in via SSH from `129.132.254.12` because the **established SSH return traffic is dropped by rule 8** before it can reach the SSH service on the server.

## Analysis of the Rules

### What works (initial connection)

Rule 2 matches the **initial** SSH SYN packet from `129.132.254.12`:

```
2: -A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT
```

The source IP `129.132.254.12` falls within `129.132.0.0/16`, and `--state NEW` matches the first packet of the TCP handshake. This packet is accepted, so the server does receive it and can respond.

### What breaks (established connection)

The problem is the **absence of a stateful tracking rule** (`ESTABLISHED,RELATED`) in the INPUT chain.

Once the initial SYN-SYN/ACK-ACK handshake completes, all subsequent packets from the SSH client (data packets, acknowledgments, etc.) are in the **ESTABLISHED** state. These packets arrive at the INPUT chain and are evaluated:

| Rule | Match? | Result |
|------|--------|--------|
| 1: `-i lo` | No (arrives on `eth0`) | Fall through |
| 2: `--state NEW` | **No** (state is ESTABLISHED) | Fall through |
| 3: `--dport 80` | No (port is 22) | Fall through |
| 4: `--dport 443` | No (port is 22) | Fall through |
| 5: `--sport 53` | No (UDP port 53 source) | Fall through |
| 6: `--dport 123` | No (NTP, not SSH) | Fall through |
| 7: `icmp` | No (protocol is TCP) | Fall through |
| 8: `-j DROP` | **Yes** (catch-all for eth0) | **DROP** |

The ESTABLISHED packets hit rule 8 and are silently dropped. The TCP stack on the server never sees the client's ACKs, so the connection stalls — the SSH session hangs and no data can be transmitted or received.

### The fix

An `ESTABLISHED,RELATED` rule must be added **near the top** of the INPUT chain (typically as the first or second rule), before any DROP or restrictive rules:

```
-A INPUT -i eth0 -m state --state ESTABLISHED,RELATED -j ACCEPT
```

This allows return traffic for already-established connections to pass through.

### Why the OUTPUT chain does not help

Rule 9 exists in the OUTPUT chain:

```
9: -A OUTPUT -i eth0 -j ACCEPT
```

Even if it were changed to `-o eth0` (which would be the correct flag for the OUTPUT chain), the OUTPUT chain is for **locally-generated** outgoing packets. The problem is in the **INPUT** chain — the server receives inbound packets from the SSH client and needs to accept them. The OUTPUT chain's ACCEPT rules do not affect whether inbound packets are accepted through the INPUT chain.

## Root Cause

**Rule 8 is a blanket DROP for all traffic on eth0**, and there is no stateful `ESTABLISHED,RELATED` rule preceding it to allow return traffic from established connections. This is one of the most common firewall configuration mistakes. Rule 2 correctly permits new SSH connections from the administrative subnet, but without stateful tracking, the connection can never be established beyond the initial handshake.
