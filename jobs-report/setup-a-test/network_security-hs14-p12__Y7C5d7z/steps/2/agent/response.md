

Greylisting is a stateful heuristic that assumes unauthorized senders will not retry failed delivery attempts. A spammer can circumvent this technique by simulating the behavior of a legitimate Mail Transfer Agent (MTA) or by manipulating the inputs (IP address) that the heuristic tracks. The primary circumvention methods are as follows:

1. **Probing (The "Scout" Method)**
   Since greylisting operates on a "two-strike" rule based on the triplet `(Source IP, Sender Address, Recipient Address)`, a spammer can send a dummy email (or a low-payload message) to the target first.
   *   **Mechanism:** If the receiving server responds with a `4xx` transient error, the spammer logs the triplet and waits for the standard backoff period (typically 10–15 minutes).
   *   **Reasoning:** When the spammer sends the actual spam payload after the wait, the receiving server identifies the triplet as a "retry" of the dummy message and accepts it. This allows the spammer to bypass the delay for the actual malicious content.

2. **IP Rotation and Distributed Infrastructure**
   Greylisting filters typically maintain state keys based on the source IP address.
   *   **Mechanism:** A spammer utilizing a large botnet can ensure that each email is sent from a distinct, rotating IP address.
   *   **Reasoning:** By varying the source IP for every recipient, the spammer ensures that the greylisting filter creates a new, untested state entry for each attempt. This negates the heuristic's ability to identify the sender as a bulk sender based on a single IP, forcing the spammer to either retry (expensive in latency) or utilize massive scale to absorb failures.

3. **Spoofing Whitelisted IP Ranges**
   To optimize performance, greylisting implementations often exempt known, trusted IP addresses (e.g., university mail servers or major ISPs) from the delay.
   *   **Mechanism:** The spammer spoofs the Source IP header of the email to match a trusted IP address.
   *   **Reasoning:** If the receiving server validates the IP address against its whitelist before checking the greylisting state, the mail is accepted immediately. (Note: This requires the spammer to also bypass authentication mechanisms like SPF/DKIM to avoid rejection on those grounds, but it specifically bypasses the greylisting heuristic).

4. **RFC-Compliant Re-queuing**
   Sophisticated spam networks implement a full SMTP client state machine that adheres to RFC 5321.
   *   **Mechanism:** When the spammer receives a `4xx` response, they do not drop the connection but instead queue the message and retry delivery after a short interval.
   *   **Reasoning:** Legitimate MTAs are required by protocol to retry on transient failures. Greylisting assumes that only legitimate senders behave this way. By mimicking legitimate protocol behavior, the spammer satisfies the greylisting heuristic and achieves delivery.