# Strategy to Link Pseudonym to Real Identity

When Eve compromises www.bob.example.com, she can implement the following strategy to potentially link Alice's pseudonym "Anne" to her real identity:

## Traffic Correlation Attack

1. **Monitor Outgoing Traffic**: Eve can monitor the outgoing traffic from www.bob.example.com to the Tor exit nodes.

2. **Timing Analysis**: By analyzing the timing of requests made by "Anne" on the website, Eve can attempt to correlate these requests with traffic patterns observed at Tor exit nodes.

3. **External Service Interaction**: If "Anne" interacts with external services (e.g., social media, email) from the same browser session or device, Eve can look for patterns that might reveal Alice's real identity.

4. **Browser Fingerprinting**: Even though Alice uses TLS and Tor, browser fingerprinting techniques can be employed to gather information about Alice's browser configuration, which might be unique enough to identify her across different sessions.

5. **Data Leakage**: Eve can analyze the content of communications for any accidental data leakage, such as IP addresses, unique identifiers, or personal information that might be included in requests or responses.

## Limitations and Considerations

While this strategy can potentially link "Anne" to Alice's real identity, it's important to note that:
- Tor's design makes such attacks difficult
- The use of TLS adds an additional layer of security
- Alice's cautious use of a pseudonym specifically for this site reduces the attack surface

However, no system is perfectly secure, and determined attackers with control over the target website can potentially exploit various vulnerabilities to de-anonymize users.