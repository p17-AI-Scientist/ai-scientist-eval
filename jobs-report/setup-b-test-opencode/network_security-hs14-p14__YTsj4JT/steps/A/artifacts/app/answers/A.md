# Question A: iptables Rule

## Problem Statement

Create an iptables rule for the firewall to prevent packets to port 23 from reaching the web server with IP address `A.B.C.D`.

## Analysis

1. **Direction of traffic**: The firewall sits between the LAN (client hosts) and the web server. Packets destined *for* the web server cross the firewall via the **FORWARD** chain — they are neither locally generated (`OUTPUT`) nor locally destined (`INPUT`).

2. **Transport protocol**: Port 23 is the well-known port for **Telnet**, which uses **TCP**. We therefore restrict the rule to TCP packets (`-p tcp`).

3. **Matching criteria**: We must match packets whose:
   - **Destination IP** is the web server (`-d A.B.C.D`), and
   - **Destination port** is 23 (`--dport 23`).

4. **Action**: The packets must be **dropped** (`-j DROP`), so the web server never receives them and the source host gets no response (unlike `-j REJECT`, which sends back a rejection).

## Rule

```bash
iptables -A FORWARD -d A.B.C.D -p tcp --dport 23 -j DROP
```

## Explanation of each part

| Component         | Meaning                                                                       |
|-------------------|-------------------------------------------------------------------------------|
| `iptables`        | The command-line tool for configuring the Linux netfilter/iptables firewall.  |
| `-A FORWARD`      | **Append** a rule to the **FORWARD** chain, which processes packets routed through the host (not destined for or originated by the firewall itself). |
| `-d A.B.C.D`      | Match packets whose **destination IP address** is `A.B.C.D` (the web server). |
| `-p tcp`          | Match packets using the **TCP** protocol, since port 23 is a TCP port (Telnet). |
| `--dport 23`      | Match packets whose **destination port** is 23.                               |
| `-j DROP`         | **Jump** to the `DROP` target — silently discard the matching packet.         |

## Why not other chains?

- `INPUT` / `OUTPUT` apply only to traffic originated by or destined to the firewall host itself, not to traffic being *forwarded* between the LAN and the web server.
- `PREROUTING` is used for DNAT (destination NAT); the rule here is a simple access-control filter, so the `FORWARD` chain is the appropriate and conventional location.

## Why DROP and not REJECT?

- `DROP` silently discards the packet, preventing the client from learning that port 23 is blocked (security through obscurity).
- `REJECT` would send an ICMP port-unreachable or TCP RST back to the source, confirming the port is closed. Both are valid, but `DROP` is the more restrictive and commonly preferred choice in security-oriented rules.
