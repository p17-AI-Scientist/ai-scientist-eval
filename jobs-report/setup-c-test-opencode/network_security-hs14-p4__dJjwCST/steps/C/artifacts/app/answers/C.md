# Answer C – Why SSH from 129.132.254.12 fails

The relevant iptables rules for incoming traffic on **eth0** are:

1. `-A INPUT -i lo -j ACCEPT`
2. `-A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT`
3‑7. Accept HTTP/HTTPS, NTP, DNS and ICMP.
8. `-A INPUT -i eth0 -j DROP`
9. All outbound traffic is allowed.

### What happens when the administrator tries to SSH
1. **SYN (client → server)** – The packet is TCP, source = 129.132.254.12, destination port = 22, state = `NEW`. It matches rule 2, so it is **accepted**.
2. **SYN‑ACK (server → client)** – This packet goes out via **OUTPUT**, which rule 9 accepts, so the reply reaches the client.
3. **ACK (client → server)** – This packet is part of the already‑established connection, therefore its connection state is `ESTABLISHED` (or `RELATED`). The rule that would match it would need to allow `ESTABLISHED,RELATED` packets on *any* destination port.
   - Rule 2 only matches **`--state NEW`** and **`--dport 22`**.
   - No other INPUT rule permits `ESTABLISHED` traffic.
   - Consequently the packet hits rule 8 (`DROP`) and is discarded.

Because the inbound **ACK** (and all subsequent data packets from the client) are dropped, the three‑way handshake never completes and the SSH session cannot be established.

### Core issue
The firewall allows only *new* SSH connections from the permitted source network but **fails to allow the returning packets of an established connection**. A typical rule to fix this is:

```bash
-A INPUT -i eth0 -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
```

Adding such a rule before the final `DROP` would let the handshake complete and the administrator could log in.
