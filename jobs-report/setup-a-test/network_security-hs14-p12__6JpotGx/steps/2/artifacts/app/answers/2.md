A spammer can circumvent greylisting by behaving like a legitimate mail transfer agent: after receiving the temporary `4xx` rejection, it queues the message and retries later using the **same greylisting triplet**—the same source IP address, envelope sender (`MAIL FROM`), and envelope recipient (`RCPT TO`). Since greylisting treats a delayed retry of the same triplet as evidence of legitimacy, the retried message will be accepted and the triplet may be whitelisted.

More concretely, the spammer can:

1. Send an initial message and retain it after the temporary rejection.
2. Wait longer than the greylisting delay.
3. Retry from the same IP with the same `MAIL FROM` and `RCPT TO`.
4. Once accepted, send further spam using the now-whitelisted triplet.

A related trick is “pre-warming”: first send a harmless message on a chosen triplet, let it pass greylisting, and then send spam on the same triplet, which is no longer delayed. Spammers can also use compromised hosts or open relays that already implement retry queues, or send from IP addresses/networks that the receiver has whitelisted. Thus greylisting only raises the cost of spam; it does not stop a sender willing to retry with a stable triplet.
