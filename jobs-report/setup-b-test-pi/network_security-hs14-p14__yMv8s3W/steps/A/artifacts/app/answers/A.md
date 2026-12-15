To prevent packets to port 23 (Telnet) from reaching the web server with IP A.B.C.D, you can use the following iptables rule:

```
iptables -A FORWARD -p tcp --destination A.B.C.D --dport 23 -j DROP
```

### Explanation:
- `-A FORWARD`: Appends the rule to the `FORWARD` chain. The `FORWARD` chain is used for packets that are being routed through the firewall.
- `-p tcp`: Specifies the protocol as TCP, which is used by Telnet.
- `--destination A.B.C.D`: Specifies the destination IP address of the web server.
- `--dport 23`: Specifies the destination port as 23, which is the default port for Telnet.
- `-j DROP`: Specifies the target of the rule as `DROP`, which discards the packets matching the rule without informing the sender.

This rule ensures that any TCP packets destined for port 23 on the web server with IP A.B.C.D are dropped by the firewall, effectively preventing Telnet access to the web server.