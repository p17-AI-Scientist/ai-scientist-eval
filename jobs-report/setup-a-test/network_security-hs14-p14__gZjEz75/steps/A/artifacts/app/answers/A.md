# Question A: iptables

Assuming the firewall is a separate router forwarding traffic to the web server, use:

```bash
iptables -I FORWARD 1 -p tcp -d A.B.C.D --dport 23 -j DROP
```

This inserts the rule at the top of the `FORWARD` chain, matches TCP packets destined for `A.B.C.D` on port 23 (Telnet), and silently drops them so they never reach the web server.

If the firewall is running directly on the web server itself, use the same match in the `INPUT` chain instead:

```bash
iptables -I INPUT 1 -p tcp -d A.B.C.D --dport 23 -j DROP
```
