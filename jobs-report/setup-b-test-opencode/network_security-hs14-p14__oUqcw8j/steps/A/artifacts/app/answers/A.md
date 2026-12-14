# Question A: iptables Rule to Block Telnet Access to the Web Server

## Analysis

We are asked to create an `iptables` rule on a **Linux firewall** that prevents packets destined for **port 23** from reaching a web server at IP address `A.B.C.D`.

### Chain selection

The firewall is a separate machine sitting between the LAN (client hosts) and the web server. Traffic from LAN clients to the web server **routs through the firewall**, meaning the firewall is **forwarding** packets rather than delivering them locally. Therefore, the rule must be placed in the **`FORWARD`** chain, not the `INPUT` chain. The `INPUT` chain would only apply if the firewall itself were the destination of the packets.

### Protocol

Port 23 is the standard port for **Telnet**, which operates over **TCP**. Therefore, the rule must specify the TCP protocol.

### Rule

```bash
iptables -A FORWARD -d A.B.C.D -p tcp --dport 23 -j DROP
```

### Explanation of each component

| Component | Meaning |
|---|---|
| `iptables` | Invokes the `iptables` packet-filtering utility. |
| `-A FORWARD` | Appends the rule to the end of the `FORWARD` chain. The `FORWARD` chain is evaluated for packets that the firewall receives but does not deliver locally — i.e., packets it needs to route to another interface. |
| `-d A.B.C.D` | Matches packets whose **destination IP address** is `A.B.C.D` (the web server). |
| `-p tcp` | Matches packets using the **TCP** protocol. Port 23 is a TCP port. |
| `--dport 23` | Matches packets whose **destination port** is `23` (Telnet). This option is only valid when `-p tcp` or `-p udp` is specified. |
| `-j DROP` | The **jump target**. `DROP` silently discards the matching packet with no response sent to the sender. |

### Rationale for using `DROP` vs. `REJECT`

- **`DROP`** silently discards the packet. The sender receives no notification, which is more security-friendly because it provides no information to a potential attacker about the existence of the blocking policy.
- **`REJECT`** would send a TCP RST or ICMP unreachable message back to the sender, which reveals that the port is being actively filtered — an information leak that aids reconnaissance.

For a firewall protecting a web server against attacks (Telnet is particularly dangerous given its unencrypted plaintext transmission), `DROP` is the more appropriate choice.

### Scope and considerations

- This rule blocks **inbound** Telnet connections to the web server. It does not affect Telnet traffic originating *from* the web server (which would need a separate rule with `-s A.B.C.D` on the source, if desired).
- The rule is appended (`-A`) to the end of the existing `FORWARD` chain, so any preceding `ACCEPT` rules for port 23 would take precedence. In a typical lock-down configuration, a default `DROP` policy on the `FORWARD` chain would be in place, or this rule would be placed early enough to take effect before any exception rules.
- If stateful packet inspection is desired (only blocking new/incoming connections, not related/established responses), one could add the `--tcp-flags SYN,FIN,RST ACK` or use connection-state matching (`-m conntrack --ctstate NEW -j DROP`), but a simple DROP on the destination port is sufficient for the stated objective.
