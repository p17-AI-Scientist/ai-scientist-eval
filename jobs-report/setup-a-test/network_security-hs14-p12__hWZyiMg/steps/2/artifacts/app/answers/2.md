Greylisting relies on the assumption that spam senders usually do not retry after a temporary SMTP failure. A spammer can circumvent this by behaving like a legitimate MTA:

- On receiving a `4xx` temporary rejection, the spammer keeps the message queued and retries later using the **same triplet**: same source IP, same envelope sender (`MAIL FROM`), and same recipient (`RCPT TO`). After the greylisting delay, the server accepts the message and often whitelists that triplet, so later messages using it bypass greylisting.
- The spammer can “pre-warm” triplets: send a first, innocuous message, wait for it to pass greylisting, and then send spam from the same triplet or use the now-whitelisted identity.
- The spammer can also use already trusted or whitelisted paths, such as compromised accounts, open relays, or legitimate bulk-mail providers, or exploit implementations that whitelist too broadly by IP address or sender rather than by the exact triplet.

Simply rotating IP addresses does not defeat a correctly implemented greylisting scheme, because each new triplet is still greylisted. The essential bypass is to retry persistently and then reuse an accepted triplet or a broader whitelist entry.
