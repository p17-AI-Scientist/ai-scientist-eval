# Question A

```bash
iptables -A FORWARD -d A.B.C.D -p tcp --dport 23 -j DROP
```

This appends a rule to the `FORWARD` chain, which handles packets routed through the firewall. It matches TCP packets destined for the web server `A.B.C.D` with destination port `23` (Telnet), and `DROP`s them so they never reach the web server.

If the rule is installed directly on the web server itself rather than on a separate firewall, use the `INPUT` chain instead:

```bash
iptables -A INPUT -d A.B.C.D -p tcp --dport 23 -j DROP
```
