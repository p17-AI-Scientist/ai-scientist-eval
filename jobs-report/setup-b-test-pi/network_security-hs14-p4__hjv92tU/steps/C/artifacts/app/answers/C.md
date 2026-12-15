# Answer C: Why SSH from 129.132.254.12 fails (3 points)

**Short answer:** The rule that permits SSH (rule 2) only matches packets with the **NEW** connection state.  Return traffic belonging to the established SSH session is therefore not accepted and is dropped by rule 8, causing the TCP three‑way handshake to never complete.

---

## Detailed reasoning

1. **Intended traffic**
   * The server must accept inbound SSH connections (TCP port 22) *only* from the administrative subnet `129.132.0.0/16`.
   * This is expressed by rule 2:
   ```
   -A INPUT -i eth0 -p tcp -s 129.132.0.0/16 --dport 22 --state NEW -j ACCEPT
   ```
   The rule matches **new** SYN packets sent by a client in the specified source range.

2. **Stateful nature of TCP**
   * A TCP connection consists of a **handshake** (SYN → SYN‑ACK → ACK) followed by bidirectional data exchange.
   * After the initial SYN packet (state `NEW`), the server’s SYN‑ACK reply and all subsequent packets belong to the **ESTABLISHED** state (or, for the first reply, `RELATED`).
   * The `--state NEW` qualifier in rule 2 therefore **does not match** any packet that is part of an already‑established connection.

3. **Subsequent rules**
   * Rules 3–7 accept traffic for HTTP/HTTPS, DNS replies, NTP, and ICMP, but **none** accept generic TCP traffic on other ports nor generic ESTABLISHED connections.
   * Rule 8 is a catch‑all drop for any remaining INPUT traffic on `eth0`:
   ```
   -A INPUT -i eth0 -j DROP
   ```
   Hence, when the server sends the SYN‑ACK (state `ESTABLISHED`) back to the client, that packet matches no earlier ACCEPT rule and is dropped.

4. **Effect on the SSH handshake**
   * The client (129.132.254.12) sends a SYN → matches rule 2 → **accepted**.
   * The server replies with SYN‑ACK → **dropped** by rule 8.
   * The client never receives the SYN‑ACK, retransmits the SYN, and eventually times out, so the SSH login fails.

5. **Why other services still work**
   * HTTP/HTTPS (rules 3 & 4) accept all inbound traffic on ports 80/443 **without** a state restriction, so the SYN‑ACK for those services is accepted.
   * NTP (rule 6) and DNS replies (rule 5) are also allowed because they match their respective sport/dport specifications.
   * Thus the problem is isolated to the SSH rule that erroneously limits itself to `--state NEW`.

6. **Correct fix**
   * Add a rule that accepts **established** and **related** traffic before the final DROP, e.g.:
   ```
   -A INPUT -i eth0 -m conntrack --ctstate ESTABLISHED,RELATED -j ACCEPT
   ```
   * Or modify rule 2 to omit the `--state NEW` qualifier (allowing both NEW and ESTABLISHED packets from the trusted subnet).

---

**Conclusion:** The administrator cannot SSH from `129.132.254.12` because the firewall only permits the initial SYN packet (state `NEW`) and drops all subsequent packets belonging to the established SSH session, causing the connection handshake to fail. The missing `ESTABLISHED,RELATED` rule (or the overly restrictive state match) is the root cause.
