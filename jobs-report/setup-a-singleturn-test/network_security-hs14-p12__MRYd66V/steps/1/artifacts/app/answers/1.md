# Answer 1 – Greylisting  

Greylisting is a mail‑transfer‑agent (MTA) anti‑spam technique that exploits the normal behavior of legitimate Mail Transfer Agents (MTAs) during the Simple Mail Transfer Protocol (SMTP) dialog. It works as follows:

1. **First delivery attempt – “temporary reject”.**  
   When an incoming SMTP connection is received, the receiving MTA extracts a **triplet** that identifies the sending server:  
   - the **IP address** (or /24 network) of the client,  
   - the **envelope sender** (MAIL FROM address), and  
   - the **envelope recipient** (RCPT TO address).  

   The triplet is looked up in a local *greylist database*. If the triple is not present, the receiving MTA returns a **temporary SMTP error code** (typically `451 4.7.1` – “try again later”). According to the SMTP specification (RFC 5321 §4.2.4), a temporary failure must cause the sending MTA to **retry** the delivery after a delay.

2. **Delay interval – natural retry of legitimate MTAs.**  
   Real MTAs are required to retry at least **once** after a configurable back‑off (often 5–30 minutes). During the retry the same triplet is used, because the sending server’s IP and the envelope addresses do not change for that retry sequence.

3. **Second attempt – “accept”.**  
   When the receiving MTA receives a subsequent connection that carries the same triplet *after* a predefined waiting period (the *greylist timeout*, e.g., 5 minutes), the entry is considered “warm” and is added to a *whitelist* (or “pass list”). The MTA now accepts the message (issues a `250 OK` response) and stores the triplet for future deliveries, bypassing the temporary rejection.

4. **Long‑term whitelist – efficiency.**  
   Once a triplet has passed the initial delay, it is remembered for a configurable *expiration* period (days to weeks). Subsequent messages from the same sender IP and envelope pair are delivered immediately, avoiding repeated delays for legitimate traffic.

---

### Why it works against spam

* **Spam bots typically do not implement SMTP retry logic.** They send the message once and abandon it after a `4xx` response, treating the temporary failure as a permanent bounce. Consequently, their messages never pass the greylist.
* **Legitimate MTAs must retry** per the SMTP standard; the required retry guarantees that genuine mail will be delivered after the short delay.
* **Triplet granularity** (IP + sender + recipient) prevents a single spammer from “warming up” the greylist for many recipients by repeatedly retrying from the same IP; each new recipient creates a new triplet and must be delayed.

---

### Limitations and mitigations

| Limitation | Effect | Typical mitigation |
|------------|--------|--------------------|
| **First‑time legitimate mail is delayed** | Users experience a short latency (minutes). | Choose a modest timeout (e.g., 5 min) and whitelist well‑known MTAs (cloud providers, large ISPs). |
| **Dynamic IPs or large sender farms** | New IPs for the same domain generate new triplets, causing repeated delays. | Use a *relaxed* source identifier (e.g., /24 network) or maintain a whitelist of known sender domains. |
| **Backscatter from forged MAIL FROM** | Greylisting may reject bounce messages that are not retried. | Apply greylisting only after the `RCPT TO` stage and combine with SPF/DKIM checks. |

---

### Formal description

Let  

- \(S = (IP, \text{MAIL FROM}, \text{RCPT TO})\) be the sender triplet,  
- \(t_0\) be the time of the first SMTP attempt with \(S\),  
- \(\Delta\) be the configured minimum delay (e.g., 5 min).

The receiving MTA maintains a set  

\[
G = \{ (S, t_{last}) \mid \text{S was seen at time } t_{last} \}
\]

When a new connection with triplet \(S'\) arrives at time \(t\):

1. If \(S' \notin G\), respond `451` and insert \((S', t)\) into \(G\).  
2. Else if \(t - t_{last}(S') \ge \Delta\), accept the message and update \(t_{last}(S') := t\).  
3. Otherwise (retry too soon), again return `451`.

The set \(G\) is periodically purged of entries older than a *whitelist expiration* \(E\) (e.g., 30 days).

---

**In summary**, greylisting delays mail delivery by temporarily rejecting first‑time SMTP attempts, leveraging the mandatory retry behavior of legitimate MTAs while many spam senders give up, thus filtering a large fraction of spam with minimal configuration overhead.
