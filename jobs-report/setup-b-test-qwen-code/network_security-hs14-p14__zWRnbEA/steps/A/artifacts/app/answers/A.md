To create an iptables rule that prevents packets destined for port 23 (Telnet) from reaching the web server with IP address A.B.C.D, you can use the following command:

```bash
sudo iptables -A FORWARD -d A.B.C.D -p tcp --dport 23 -j DROP
```

### Explanation:
1. **`sudo iptables -A FORWARD`**: This appends a rule to the `FORWARD` chain, which is used for packets that are being routed through the firewall.
2. **`-d A.B.C.D`**: This specifies the destination IP address of the web server.
3. **`-p tcp --dport 23`**: This specifies the protocol (TCP) and the destination port (23, which is the port for Telnet).
4. **`-j DROP`**: This specifies the target action, which is to drop the packets that match this rule.

By adding this rule, any packets attempting to reach the web server on port 23 will be dropped by the firewall, effectively preventing Telnet access to the web server.