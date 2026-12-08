

# Question A: iptables

## Analysis
Port 23 is the standard port for the Telnet protocol, which operates over TCP. To prevent these packets from reaching the web server located at IP address `A.B.C.D`, we must create a firewall rule that matches traffic destined for this IP and port, and then discards it. 

The rule should target the `INPUT` chain (assuming the firewall is running directly on the web server). It specifies the destination address with `-d`, the protocol with `-p`, and the destination port with `--dport`. The action `-j DROP` ensures the packets are silently discarded and do not reach the server.

## iptables Command
```bash
iptables -A INPUT -d A.B.C.D -p tcp --dport 23 -j DROP
```