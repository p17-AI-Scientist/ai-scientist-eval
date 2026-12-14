To prevent packets to port 23 from reaching the web server with IP A.B.C.D, we need to create an iptables rule that drops or rejects traffic destined for that port and IP address. Below is the iptables rule to achieve this:

```bash
sudo iptables -A INPUT -p tcp --dport 23 -d A.B.C.D -j DROP
```

### Explanation:
- `-A INPUT`: Appends the rule to the INPUT chain, which handles incoming packets.
- `-p tcp`: Specifies the protocol as TCP.
- `--dport 23`: Specifies the destination port as 23 (Telnet).
- `-d A.B.C.D`: Specifies the destination IP address as A.B.C.D.
- `-j DROP`: Specifies the target action as DROP, which discards the packets without informing the sender.

This rule ensures that any TCP packets destined for port 23 on the web server with IP A.B.C.D are dropped, effectively preventing access to the Telnet service on that server.