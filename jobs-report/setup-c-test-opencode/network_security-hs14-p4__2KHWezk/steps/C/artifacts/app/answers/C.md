# Answer to Question C: Firewalls (3 points)

## Question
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

The administrator cannot log in via SSH from 129.132.254.12 due to the specific iptables rules configured on the server. Let's analyze the rules one by one to understand why:

1. **Rule 1**: `-A INPUT -i lo -j ACCEPT`
   - This rule accepts all traffic on the loopback interface (lo). This is standard and does not affect external connections.

2. **Rule 2**: `-A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT`
   - This rule accepts new TCP connections from the 129.132.0.0/16 network to port 22 (SSH) on the eth0 interface.
   - The key point here is that it only accepts new connections (`--state NEW`) from the 129.132.0.0/16 network.
   - The IP address 129.132.254.12 is within the 129.132.0.0/16 network, so new SSH connections from this IP should be accepted.

3. **Rule 3**: `-A INPUT -i eth0 -p tcp --dport 80 -j ACCEPT`
   - This rule accepts all TCP connections to port 80 (HTTP) on the eth0 interface.

4. **Rule 4**: `-A INPUT -i eth0 -p tcp --dport 443 -j ACCEPT`
   - This rule accepts all TCP connections to port 443 (HTTPS) on the eth0 interface.

5. **Rule 5**: `-A INPUT -i eth0 -p udp --sport 53 -j ACCEPT`
   - This rule accepts UDP traffic with source port 53 (DNS) on the eth0 interface.

6. **Rule 6**: `-A INPUT -i eth0 -p udp --dport 123 -j ACCEPT`
   - This rule accepts UDP traffic to port 123 (NTP) on the eth0 interface.

7. **Rule 7**: `-A INPUT -i eth0 -p icmp -j ACCEPT`
   - This rule accepts all ICMP traffic on the eth0 interface.

8. **Rule 8**: `-A INPUT -i eth0 -j DROP`
   - This rule drops all remaining traffic on the eth0 interface that has not been accepted by the previous rules.

9. **Rule 9**: `-A OUTPUT -i eth0 -j ACCEPT`
   - This rule accepts all outgoing traffic on the eth0 interface.

## Analysis

The issue lies in Rule 2, which only accepts new SSH connections (`--state NEW`) from the 129.132.0.0/16 network. When the administrator tries to log in via SSH from 129.132.254.12, the initial connection attempt is accepted by Rule 2. However, subsequent packets in the SSH session (which are not in the `NEW` state) are not explicitly accepted by any rule. Since Rule 8 drops all remaining traffic, these subsequent packets are dropped, effectively terminating the SSH connection.

## Solution

To allow SSH connections from 129.132.254.12, the firewall rules should be adjusted to accept all established and related traffic for SSH. This can be done by adding a rule to accept established and related connections:

```
-A INPUT -i eth0 -p tcp --dport 22 -m state --state ESTABLISHED,RELATED -j ACCEPT
```

This rule ensures that once an SSH connection is established, all subsequent packets in the session are accepted, allowing the administrator to log in successfully.