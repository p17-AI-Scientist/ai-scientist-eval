# Question A: iptables Rule

## Problem

Create an iptables rule for the firewall to prevent packets to port 23 from reaching the web server with IP: A.B.C.D.

## Answer

The required iptables rule is:

```
iptables -A FORWARD -d A.B.C.D -p tcp --dport 23 -j DROP
```

## Reasoning

1. **Chain selection (`FORWARD`)**: The firewall sits between the LAN and the web server, so packets destined for the web server arrive at the firewall and are routed (forwarded) to it. The firewall itself is not the destination of these packets; the web server (A.B.C.D) is. Therefore, the rule belongs in the `FORWARD` chain, not the `INPUT` chain (which only processes packets whose final destination is the firewall itself).

2. **Destination IP (`-d A.B.C.D`)**: We want to block traffic specifically targeting the web server, so we match packets with destination address `A.B.C.D`.

3. **Protocol (`-p tcp`)**: Port 23 is the well-known port for Telnet, which operates over TCP. We explicitly specify the TCP protocol to ensure the `--dport` match is valid (port matching is only meaningful for connection-oriented or multiplexed protocols like TCP and UDP).

4. **Destination port (`--dport 23`)**: This matches any TCP packet destined for port 23 on the web server, i.e., any Telnet connection attempt.

5. **Action (`-j DROP`)**: The `DROP` target silently discards the matching packets, preventing them from reaching the web server. An alternative would be `-j REJECT`, but `DROP` provides an additional layer of security by not sending any response to the sender, thus not leaking information about the blocked port.

The rule is appended (`-A`) to the end of the `FORWARD` chain, meaning it is evaluated after any preceding rules. If the firewall has prior ACCEPT rules for Telnet traffic, this DROP rule should either be placed before them or use `-I FORWARD` (insert at the top) instead of `-A FORWARD` to ensure the block takes effect.
