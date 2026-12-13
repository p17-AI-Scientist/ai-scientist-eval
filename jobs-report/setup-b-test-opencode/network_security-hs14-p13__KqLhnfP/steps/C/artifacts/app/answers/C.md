# Topic: Onion Routing and Pseudonymity

## Question C: Onion Routing and Pseudonymity

Alice uses the TOR onion routing anonymity service to browse www.bob.example.com. She authenticates to the website using a pseudonym ("Anne") that she only uses when connecting to www.bob.example.com, and always uses TLS when connecting to the website. Eve compromises www.bob.example.com, and would like to know the real identity of "Anne". Name one strategy she could follow to link Alice's pseudonym back to her identity.

### Strategy to Link Pseudonym to Real Identity

One strategy Eve could follow to link Alice's pseudonym "Anne" back to her real identity is to exploit the timing and pattern of communications. Here's how this strategy could work:

1. **Monitor Traffic Patterns:** Eve, having compromised www.bob.example.com, can monitor the timing and pattern of communications from the pseudonym "Anne". She can record the times when "Anne" logs in, the duration of sessions, and the specific actions taken during those sessions.

2. **Correlate with External Observations:** Eve can correlate the observed traffic patterns with external observations. For example, she could look for correlations between the login times of "Anne" and known activities or whereabouts of potential candidates for Alice's real identity. This could involve monitoring social media posts, public records, or other publicly available information that might indicate when and where Alice is active.

3. **Exploit Unique Behavior:** If "Anne" exhibits unique behavior patterns or preferences while using the website, Eve could use these patterns to narrow down the possible candidates for Alice's real identity. For instance, if "Anne" consistently accesses specific content or uses particular features of the website in a unique way, Eve could look for individuals who exhibit similar behavior in other contexts.

4. **Phishing Attacks:** Eve could launch targeted phishing attacks aimed at individuals who fit the profile of Alice. By sending emails or messages that appear to come from www.bob.example.com, Eve could attempt to trick Alice into revealing more information about herself, such as her real name, email address, or other identifying details.

5. **Traffic Analysis:** While TOR provides anonymity by routing traffic through multiple nodes, Eve could attempt to perform traffic analysis. By analyzing the timing and volume of traffic entering and exiting the TOR network, Eve might be able to correlate patterns and identify the real IP address of Alice.