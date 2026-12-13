## Question C: Firewalls (3 points)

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

## How to submit

Write your complete answer to `/app/answers/C.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
