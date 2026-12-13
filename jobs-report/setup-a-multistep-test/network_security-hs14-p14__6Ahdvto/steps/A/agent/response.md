

### Answer to Question A: iptables Rule

```bash
iptables -A FORWARD -p tcp -d A.B.C.D --dport 23 -j DROP
```

#### Rigorous Reasoning

1. **Chain Selection (`FORWARD`)**  
   The lab environment describes a Linux firewall that connects a LAN to a web server. Traffic originating from LAN clients and destined for the web server will be routed through the firewall. In the Netfilter/iptables framework, packets that are not addressed to the firewall host itself but are being routed by it are processed in the `FORWARD` chain. Therefore, blocking rules for transit traffic must be applied to `FORWARD`. (If the firewall were explicitly using NAT or acting as a transparent bridge, the chain choice might vary, but `FORWARD` is the standard and correct chain for a routed host-based firewall.)

2. **Protocol Specification (`-p tcp`)**  
   Port 23 is officially assigned to the Telnet protocol, which is a TCP-based service. Specifying `-p tcp` ensures the match is constrained to the TCP transport layer, preventing the rule from inadvertently matching UDP or ICMP traffic that happens to carry a `23` in an irrelevant field.

3. **Destination Address Match (`-d A.B.C.D`)**  
   The requirement explicitly states that only packets destined for the web server should be blocked. The `-d` flag matches the IPv4 destination address field in the IP header. Using `-d A.B.C.D` scopes the rule strictly to the target host, preserving connectivity for all other LAN clients and services.

4. **Destination Port Match (`--dport 23`)**  
   The `--dport` extension (`-m tcp` is implicitly invoked when `--dport` is used) matches the destination port number in the TCP header. This ensures that only Telnet sessions are intercepted, leaving other services (e.g., HTTP/HTTPS, SSH) untouched on the same host.

5. **Target Action (`-j DROP`)**  
   The `-j DROP` target instructs the kernel's packet filtering subsystem to silently discard matching packets without sending any response. In security-oriented configurations, `DROP` is preferred over `REJECT` because it provides cryptographic/network-level stealth: it does not generate ICMP "port unreachable" or TCP RST packets, which could otherwise aid an attacker in host/service discovery. The rule is appended with `-A` so it is evaluated after existing acceptance rules, but in a properly structured firewall policy, it would typically be placed early in the chain to drop unauthorized traffic immediately.

**Implementation Note:** To ensure the rule is active after a reboot, it must be persisted using the distribution's native mechanism (e.g., `iptables-save > /etc/iptables/rules.v4` on Debian/Ubuntu, or `netfilter-persistent save` on Debian-based systems).