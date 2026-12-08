

```markdown
**Greylisting** is an anti-spam methodology that filters incoming email by exploiting the difference in persistence and retry logic between legitimate Mail Transfer Agents (MTAs) and automated spam-sending bots. It operates through the following mechanism:

1. **Transient Rejection (4xx Response):** When an incoming email arrives from a sender IP address that the receiving server has not previously encountered, the server does not immediately accept or permanently reject the message. Instead, it temporarily rejects the message by returning a transient SMTP error code (typically a `4xx` response, such as `451 "Try again later"`).

2. **Legitimate Retry Behavior:** Per email transmission standards (e.g., RFC 2821 / RFC 5321), compliant and legitimate MTAs are required to queue a message upon receiving a transient failure. They are programmed to retry delivery to the recipient's server after a defined interval (usually 3 to 5 minutes).

3. **Spam Bot Behavior:** Most automated spam-sending bots, worms, and malware-infected hosts are designed to be "fire-and-forget." They transmit the email once and do not possess the stateful logic or persistence required to retry delivery when faced with a temporary server unavailability. Consequently, their spam delivery fails immediately.

4. **Triplet Caching (Whitelisting):** If the sender retries after the initial delay window, the receiving server identifies the source as likely legitimate. It records a "triplet"—consisting of the **client IP address**, the **sender email address**, and the **recipient email address**—in a local cache. Future emails matching this specific triplet are accepted immediately, bypassing the temporary rejection and initial delay.

By enforcing this brief hold for unknown senders, greylisting effectively blocks the vast majority of unsolicited automated spam while permitting legitimate, standards-compliant email delivery (albeit with a slight initial latency).
```