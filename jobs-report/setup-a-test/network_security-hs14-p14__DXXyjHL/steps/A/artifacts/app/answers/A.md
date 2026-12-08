# A. iptables rule

Assuming the firewall is a separate router and the web server is behind it, use the `FORWARD` chain:

```bash
iptables -I FORWARD -p tcp -d A.B.C.D --dport 23 -j DROP
```

Reasoning:

- `-I FORWARD` inserts the rule at the beginning of the `FORWARD` chain, so it is evaluated before any existing `ACCEPT` rule. If using `-A`, an earlier accept rule could let the packets through.
- `FORWARD` is the correct chain for packets that are routed through the firewall to another host, such as the web server.
- `-p tcp` matches TCP traffic. Port 23 is Telnet, which uses TCP.
- `-d A.B.C.D` matches packets whose destination is the web server.
- `--dport 23` matches packets whose TCP destination port is 23.
- `-j DROP` silently discards matching packets, so they cannot reach the web server.

If the rule is instead being installed directly on the web server itself, replace `FORWARD` with `INPUT`:

```bash
iptables -I INPUT -p tcp -d A.B.C.D --dport 23 -j DROP
```

because traffic destined to the local host is handled by the `INPUT` chain.
