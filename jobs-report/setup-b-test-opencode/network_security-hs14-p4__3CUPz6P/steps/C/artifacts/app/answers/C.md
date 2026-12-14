# Question C: Firewalls (3 points)

A Linux server with a single interface eth0 has the following iptables rules:
```
1: -A INPUT -i lo -j ACCEPT
2: -A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT
3: -A INPUT -i eth0 -p tcp --dport 80 -j ACCEPT
4: -A INPUT -i eth0 -p tcp --dport 443 -j ACCEPT
5: -A INPUT -i eth0 -p udp --sport 53 -j ACCEPT
6: -A INPUT -i eth0 -p udp --dport 123 -j ACCEPT
7: -A INPUT -i eth0 -p icmp -j ACCEPT
8: -A INPUT -i eth0 -j DROP
9: -A OUTPUT -i eth0 -j ACCEPT
```
The server provides HTTP and HTTPS services, synchronizes its clock to a public NTP pool, and is remotely administered via SSH. After establishing these firewall rules, the administrator can no longer log in via SSH from 129.132.254.12. Why not?

## Answer

The administrator can no longer log in via SSH from 129.132.254.12 because of the specific iptables rule configuration. Let's analyze the rules step by step to understand why:

1. **Rule 1**: `-A INPUT -i lo -j ACCEPT`
   - This rule accepts all traffic on the loopback interface (`lo`). This is standard and does not affect external traffic.

2. **Rule 2**: `-A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT`
   - This rule accepts new TCP connections to port 22 (SSH) from the source IP range `129.132.0.0/16`. The IP address `129.132.254.12` falls within this range, so this rule should allow SSH connections from this IP address.

3. **Rule 3**: `-A INPUT -i eth0 -p tcp --dport 80 -j ACCEPT`
   - This rule accepts all TCP traffic to port 80 (HTTP) on the `eth0` interface.

4. **Rule 4**: `-A INPUT -i eth0 -p tcp --dport 443 -j ACCEPT`
   - This rule accepts all TCP traffic to port 443 (HTTPS) on the `eth0` interface.

5. **Rule 5**: `-A INPUT -i eth0 -p udp --sport 53 -j ACCEPT`
   - This rule accepts UDP traffic with the source port 53 (DNS responses) on the `eth0` interface.

6. **Rule 6**: `-A INPUT -i eth0 -p udp --dport 123 -j ACCEPT`
   - This rule accepts UDP traffic to port 123 (NTP) on the `eth0` interface.

7. **Rule 7**: `-A INPUT -i eth0 -p icmp -j ACCEPT`
   - This rule accepts all ICMP traffic on the `eth0` interface.

8. **Rule 8**: `-A INPUT -i eth0 -j DROP`
   - This rule drops all remaining traffic on the `eth0` interface that has not been accepted by the previous rules.

9. **Rule 9**: `-A OUTPUT -i eth0 -j ACCEPT`
   - This rule accepts all outgoing traffic on the `eth0` interface.

### Analysis:
The issue lies in the interaction between Rule 2 and Rule 8. Rule 2 is intended to allow SSH connections from the `129.132.0.0/16` network. However, the `--state NEW` condition in Rule 2 means that it only accepts new SSH connections. It does not account for the established and related states of the SSH connection.

When an SSH connection is established, it involves multiple packets in different states (NEW, ESTABLISHED, RELATED). Rule 2 only allows the NEW state, which means that the initial connection attempt is allowed, but the subsequent packets (ESTABLISHED and RELATED states) are not explicitly allowed. As a result, these packets are caught by Rule 8 and dropped, causing the SSH connection to fail.

### Solution:
To fix this issue, the administrator should modify Rule 2 to include the ESTABLISHED and RELATED states. The corrected rule should look like this:
```
-A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 -m state --state NEW,ESTABLISHED,RELATED -j ACCEPT
```
This change ensures that all states of the SSH connection are allowed, not just the NEW state.