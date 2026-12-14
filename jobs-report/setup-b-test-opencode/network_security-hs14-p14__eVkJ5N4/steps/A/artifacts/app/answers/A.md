# Question A: iptables — Blocking Telnet to the Web Server

## Analysis

The firewall sits between the LAN (with client hosts) and the web server. Traffic from LAN clients to the web server traverses the firewall via routing, so it passes through the `FORWARD` chain of the iptables filter table.

Port 23 is the well-known port for **Telnet**, which uses **TCP**. We need to prevent any TCP packets destined for port 23 on the web server (IP address `A.B.C.D`) from reaching it.

## Rule

```bash
iptables -A FORWARD -d A.B.C.D -p tcp --dport 23 -j DROP
```

## Explanation of each component

| Component | Meaning |
|---|---|
| `-A FORWARD` | Appends the rule to the **FORWARD** chain. The `FORWARD` chain is used for packets that are routed *through* the firewall (i.e., packets arriving from the LAN interface and being forwarded to the web server, or vice versa). Since the web server is not a local host of the firewall, the traffic is forwarded, not locally delivered. |
| `-d A.B.C.D` | Matches packets whose **destination IP address** is `A.B.C.D` (the web server). This ensures we only block traffic targeting the web server, not any other host. |
| `-p tcp` | Restricts the rule to **TCP** protocol packets. Telnet runs over TCP, and UDP port 23 is not used for any standard service in this context. Matching only TCP avoids unnecessarily affecting other protocols. |
| `--dport 23` | Further restricts the rule to packets whose **destination port** is 23 (the Telnet port). Only packets intended to establish a Telnet connection to the web server are blocked. |
| `-j DROP` | The target action: **DROP** silently discards matching packets without sending any response to the sender. (An alternative would be `-j REJECT`, which sends a TCP reset or ICMP unreachable message, but DROP is preferred for a more opaque security posture.) |

## Why not the `OUTPUT` or `INPUT` chains?

- The `INPUT` chain handles packets destined for the **firewall itself** — not applicable here since the destination is the web server.
- The `OUTPUT` chain handles packets **generated locally** by the firewall — also not applicable.

## Why `FORWARD` and not `PREROUTING`?

The `PREROUTING` chain in the `raw` or `mangle` table operates before routing decisions. While it *could* be used, the conventional and clearest placement for access-control filtering is the `FORWARD` chain in the default `filter` table, which is applied after routing has determined the packet should be forwarded.

## Summary

The rule `-A FORWARD -d A.B.C.D -p tcp --dport 23 -j DROP` effectively blocks all Telnet traffic destined for the web server at IP address `A.B.C.D`, while allowing all other traffic to pass through the firewall unchanged.
