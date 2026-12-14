To create an iptables rule that prevents packets from reaching port 23 (Telnet) on the web server with IP address A.B.C.D, you can use the following command:

```sh
iptables -A INPUT -p tcp --dport 23 -d A.B.C.D -j DROP
```

### Explanation:

1. **`iptables -A INPUT`**: This appends a rule to the INPUT chain, which handles incoming packets.
2. **`-p tcp`**: Specifies that the rule applies to TCP packets.
3. **`--dport 23`**: Targets packets destined for port 23 (Telnet).
4. **`-d A.B.C.D`**: Specifies the destination IP address of the web server.
5. **`-j DROP`**: Drops the packets that match the specified criteria, effectively blocking them from reaching the web server.

This rule ensures that any TCP packets destined for port 23 on the web server with IP address A.B.C.D are dropped by the firewall, preventing access to the Telnet service on that server.