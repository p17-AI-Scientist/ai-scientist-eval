# Question C: Why SSH Login Fails

## Analysis of the iptables Rules

Let us trace the traffic flow for an SSH connection initiated from the administrator's machine at `129.132.254.12` to the server's port 22.

### Step 1: Initial SYN packet (client → server)

The administrator's SSH client sends a SYN packet with:

- Source IP: `129.132.254.12` (within `129.132.0.0/16` ✓)
- Source port: ephemeral
- Destination IP: server's eth0 IP
- Destination port: 22
- TCP state/flags: SYN (new connection)
- Incoming interface: `eth0`

This traverses the INPUT chain:

| Rule | Match? | Result |
|------|--------|--------|
| 1. `-i lo -j ACCEPT` | No — interface is `eth0` | Skip |
| **2. `-i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT`** | **Yes** | **ACCEPT ✓** |

The initial SYN is accepted.

### Step 2: Server's SYN-ACK response (server → client)

The SSH daemon generates a SYN-ACK. This traverses the OUTPUT chain:

| Rule | Match? | Result |
|------|--------|--------|
| 9. `-A OUTPUT -i eth0 -j ACCEPT` | No — locally generated packets enter the OUTPUT chain via the loopback interface, not `eth0` | No match |

There is no further rule in the OUTPUT chain. If the default policy for the OUTPUT chain is ACCEPT (the problem does not state otherwise), the SYN-ACK is sent out. (Even if it were not sent, the problem would manifest differently — see below.)

### Step 3: Client's ACK packet (client → server)

The client responds with an ACK. This packet has:

- Source IP: `129.132.254.12`
- Destination port: 22
- TCP state: **ESTABLISHED**

This traverses the INPUT chain:

| Rule | Match? | Result |
|------|--------|--------|
| 1. `-i lo` | No | Skip |
| 2. `--state NEW` | **No — state is ESTABLISHED, not NEW** | Skip |
| 3. `--dport 80` | No | Skip |
| 4. `--dport 443` | No | Skip |
| 5. `--sport 53` (udp) | No | Skip |
| 6. `--dport 123` (udp) | No | Skip |
| 7. `icmp` | No | Skip |
| **8. `-i eth0 -j DROP`** | **Yes** | **DROP ✗** |

**The ACK packet is silently dropped.**

### Conclusion: The Three-Way Handshake Never Completes

The **root cause** is that rule 2 matches only packets with state `NEW`. It does not accept `ESTABLISHED` or `RELATED` connections. After the initial SYN is accepted, the client's ACK (and all subsequent data packets) fall through all specific ACCEPT rules and are hit by rule 8's unconditional DROP.

The TCP three-way handshake never completes because the server's SYN-ACK and the client's ACK cannot traverse the INPUT chain. The connection is never established, and the SSH daemon never receives the data needed to authenticate the user.

## The Fix

The administrator needs a rule to accept established and related inbound connections, typically placed **before** the catch-all DROP rule. For example:

```
-A INPUT -i eth0 -m state --state ESTABLISHED,RELATED -j ACCEPT
```

This rule should be inserted before rule 8 so that return traffic for all permitted outbound-initiated and previously-accepted connections is allowed through.
