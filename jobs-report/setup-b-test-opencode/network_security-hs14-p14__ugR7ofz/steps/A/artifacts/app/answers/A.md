To create an iptables rule that prevents packets from reaching port 23 (Telnet) on the web server with IP address A.B.C.D, you can use the following command:

```bash
iptables -A INPUT -p tcp --dport 23 -d A.B.C.D -j DROP
```

### Explanation:

1. **`iptables -A INPUT`**: This appends a rule to the INPUT chain, which handles incoming packets.
2. **`-p tcp`**: This specifies that the rule applies to TCP packets.
3. **`--dport 23`**: This specifies that the rule applies to packets destined for port 23 (Telnet).
4. **`-d A.B.C.D`**: This specifies that the rule applies to packets destined for the IP address A.B.C.D.
5. **`-j DROP`**: This specifies that packets matching the rule should be dropped.

This rule ensures that any TCP packet destined for port 23 on the web server with IP address A.B.C.D is dropped, effectively preventing Telnet access to that server.