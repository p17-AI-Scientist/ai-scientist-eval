# Question C: SSH Connection Blocked by Firewall

## Analysis of the iptables Rules

Let me trace what happens to the SSH connection from 129.132.254.12 to the server.

### Does the initial connection match?

The admin's source IP is **129.132.254.12**, which falls within the `129.132.0.0/16` network. The initial SSH TCP SYN packet would be evaluated against the INPUT chain rules:

1. **Rule 1**: `-A INPUT -i lo -j ACCEPT` — This is the loopback interface. The packet arrives on eth0, so **no match**.
2. **Rule 2**: `-A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT` — This **does match**: arrives on eth0, TCP, source in 129.132.0.0/16, destination port 22, state NEW. Result: **ACCEPT**.

The initial SYN is accepted and the TCP three-way handshake proceeds. The connection transitions from NEW to ESTABLISHED.

### What happens to subsequent packets?

Once the SSH connection is established, all subsequent packets carry state **ESTABLISHED** (or RELATED). These packets continue to be evaluated against the INPUT chain:

1. **Rule 2**: `--state NEW` — Only matches new connection attempts. Subsequent packets have state ESTABLISHED, so **no match**.
2. **Rules 3–4**: TCP ports 80 and 443 — SSH uses port 22, so **no match**.
3. **Rules 5–6**: UDP ports — SSH is TCP, so **no match**.
4. **Rule 7**: ICMP — SSH is TCP, so **no match**.
5. **Rule 8**: `-A INPUT -i eth0 -j DROP` — No rule matched before this point, so this rule **catches and DROPs** all remaining eth0 INPUT traffic, including the ESTABLISHED SSH packets carrying login credentials and session data.

## Root Cause

**Rule 2 uses `--state NEW`, which means it only permits the initial TCP SYN packet. All subsequent packets of the established SSH connection (which have state ESTABLISHED) are not matched by any ACCEPT rule before rule 8 and are dropped.**

This is a common firewall misconfiguration. The fix is to add an ESTABLISHED/RELATED rule, such as:

```
-A INPUT -i eth0 -p tcp --dport 22 -m state --state ESTABLISHED,RELATED -j ACCEPT
```

or more generally (and commonly placed early in the chain):

```
-A INPUT -m state --state ESTABLISHED,RELATED -j ACCEPT
```

This would allow return traffic for already-established connections through the firewall.

## Secondary Issue: The OUTPUT Chain Rule

Rule 9 has an additional bug:

```
9: -A OUTPUT -i eth0 -j ACCEPT
```

In the **OUTPUT** chain, the `-i` flag checks the **incoming** interface. Packets in the OUTPUT chain are locally generated and do not arrive on any network interface (the incoming interface is undefined). The correct flag for matching the outgoing interface in the OUTPUT chain is `-o`. Since `-i eth0` never matches locally generated output packets, rule 9 is effectively a **no-op**.

If the default policy for the OUTPUT chain is **DROP**, this would block all outgoing traffic, including the server's TCP ACKs and data responses to the SSH client. Even if the OUTPUT default policy is ACCEPT, the **INPUT chain issue alone** (ESTABLISHED inbound SSH packets being dropped by rule 8) is sufficient to prevent SSH from functioning.

## Conclusion

The administrator cannot log in because **rule 2 only permits NEW TCP connections on port 22; once the connection is established, all subsequent ESTABLISHED-state SSH packets are silently dropped by rule 8**. A rule allowing ESTABLISHED (and RELATED) connections is missing from the INPUT chain.
