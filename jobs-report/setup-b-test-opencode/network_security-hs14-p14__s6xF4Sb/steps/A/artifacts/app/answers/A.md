To create an iptables rule that prevents packets from reaching port 23 (Telnet) on the web server with IP address A.B.C.D, you can use the following command:

```sh
iptables -A INPUT -p tcp --dport 23 -d A.B.C.D -j DROP
```

### Explanation:

1. **`iptables -A INPUT`**: This appends a rule to the INPUT chain, which handles incoming packets.
2. **`-p tcp`**: This specifies that the rule applies to TCP packets.
3. **`--dport 23`**: This specifies that the rule applies to packets destined for port 23 (Telnet).
4. **`-d A.B.C.D`**: This specifies that the rule applies to packets destined for the IP address A.B.C.D.
5. **`-j DROP`**: This specifies that packets matching the rule should be dropped, effectively preventing them from reaching the web server.

This rule ensures that any TCP packets destined for port 23 on the web server with IP address A.B.C.D are dropped by the firewall, thus preventing access to the Telnet service on that server.