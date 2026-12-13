

Greylisting is an anti-spam technique that mitigates unsolicited email by temporarily rejecting initial SMTP delivery attempts and relying on the sender’s compliance with standard retry semantics.

**Mechanism and State Management**
When a receiving Mail Transfer Agent (MTA) receives the first message from a specific combination of source IP address, EHLO/HELO domain, and sender email address (collectively termed a “triplet”), it does not accept or permanently reject the message. Instead, it responds with a temporary SMTP error code (typically a 4xx series, such as 450, 451, or 452). The receiving server records this triplet in a state database and defers processing until the first successful delivery or cache expiration.

**Rationale and Protocol Compliance**
The technique exploits a behavioral divergence between compliant MTAs and spam-generating infrastructure. RFC 5321 specifies that a 4xx response indicates a temporary failure, obligating the sending server to queue the message and attempt re-delivery after a short delay (commonly 3–5 minutes). Legitimate MTAs implement this retry logic deterministically. Conversely, many spam bots, open relays, and compromised hosts prioritize throughput and resource efficiency over standards compliance; they rarely implement full queue management and typically abandon the transaction after the first failure.

**Lifecycle and Operational Parameters**
Once the sending MTA successfully re-transmits the message and the triplet matches a cached entry, the receiving server accepts the email and starts (or resets) a whitelisting timer. During a configurable time window (typically 3–5 days), subsequent messages from the same triplet are accepted immediately without rejection. After the window elapses, the triplet is purged from the cache, forcing re-validation on next contact. The technique’s security-posture relies on correctly tuning the retry delay and cache expiry: delays that are too long degrade legitimate mail delivery latency, while overly aggressive cache eviction reintroduces latency and state overhead, and excessively large caches risk memory exhaustion.