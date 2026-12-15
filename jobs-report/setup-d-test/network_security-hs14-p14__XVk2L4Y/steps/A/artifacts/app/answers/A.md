# Question A: iptables Rule

## Answer

```bash
iptables -A FORWARD -d A.B.C.D -p tcp --dport 23 -j DROP
```

## Reasoning

The firewall connects a LAN to a web server. Packets originating from client hosts on the LAN and destined for the web server at IP `A.B.C.D` pass through the firewall and are **forwarded** between the two network segments. Such packets traverse the `FORWARD` chain of the `filter` table in iptables, not the `INPUT` chain (which only applies to packets locally destined for the firewall itself).

To block Telnet traffic (port 23) from reaching the web server, the rule must:

1. **Chain:** `FORWARD` — because packets are being routed through the firewall.
2. **Destination IP:** `-d A.B.C.D` — to target only traffic destined for the web server.
3. **Protocol:** `-p tcp` — port 23 is the standard TCP port for Telnet.
4. **Destination port:** `--dport 23` — matches packets destined for port 23.
5. **Target:** `-j DROP` — silently discards matching packets, preventing them from ever reaching the web server.

### Why not other chains?

- **`INPUT`**: This chain processes packets whose destination is the firewall host itself. Since the web server is a separate host behind the firewall, these packets are forwarded, not locally delivered.
- **`OUTPUT`**: This chain is for packets generated locally by the firewall host.

### Alternative variants

- **`REJECT`** instead of `DROP` would send an ICMP port-unreachable message back to the sender. While this would also prevent the packets from reaching the web server, `DROP` is more standard for firewall hardening as it avoids leaking information about the blocked port.
