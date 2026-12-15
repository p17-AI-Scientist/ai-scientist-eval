```bash
iptables -A FORWARD -p tcp --dport 23 -d A.B.C.D -j DROP
```

### Explanation:
- `-A FORWARD`: Appends the rule to the `FORWARD` chain, which is used for packets being routed through the firewall.
- `-p tcp`: Specifies the protocol as TCP.
- `--dport 23`: Specifies the destination port as 23 (Telnet).
- `-d A.B.C.D`: Specifies the destination IP address as `A.B.C.D`.
- `-j DROP`: Specifies the target action as `DROP`, which discards the packets matching the rule.

This rule ensures that any TCP packets destined for port 23 on the web server with IP `A.B.C.D` are dropped by the firewall, preventing them from reaching the web server.