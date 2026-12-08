

Greylisting is a heuristic anti-spam technique that leverages the behavioral differences between legitimate Mail Transfer Agents (MTAs) and automated spam-sending infrastructure. Its operation is governed by the SMTP protocol specifications (RFC 5321) and proceeds in the following steps:

1. **State Tracking (The Triplet):** Upon receiving an incoming SMTP envelope, the greylisting MTA extracts a tuple consisting of the sender's IP address, the envelope sender address, and the recipient address. This triplet is logged in a temporary state database.
2. **Temporary Rejection (4xx Reply):** The server intentionally denies immediate delivery by responding with a 4xx-class SMTP status code (e.g., `450` or `451`). This signals a transient failure rather than a permanent rejection.
3. **Protocol-Enforced Retry:** According to RFC 5321, conformant MTAs must queue messages that receive a 4xx response and automatically retry delivery after a backoff interval (typically 3–15 minutes).
4. **Acceptance on Second Attempt:** When the same sender triplet returns after the waiting period, the receiving server recognizes it in its database and replies with a 2xx success code, accepting the message for further processing.
5. **State Expiration:** Database entries are configured with a time-to-live (TTL) to prevent unbounded memory growth, after which the triplet is treated as new.

**Rigorous Reasoning:**
- **Legitimacy vs. Spam Architecture:** Well-maintained MTAs are required to handle transient failures gracefully to ensure mail delivery reliability. Conversely, spam bots and mass-mailing scripts are optimized for high-volume, low-latency throughput. Implementing retry logic increases latency, operational costs, and risk of IP reputation degradation for the attacker. Therefore, most spam infrastructure intentionally skips retries.
- **Attack Surface Reduction:** By deferring content inspection until after the second attempt, greylisting avoids CPU-intensive analysis (e.g., signature scanning, DNSBL queries, or heuristic filtering) for the majority of unsolicited traffic. The filtering is performed purely at the transport layer with minimal resource overhead.
- **Limitations:** Greylisting is not a cryptographic or content-based guarantee. It can be bypassed by sophisticated operators who implement proper retry queues, use pre-cleared relay chains, or spoof trusted source IPs. However, it remains highly effective against opportunistic, script-driven spam campaigns.