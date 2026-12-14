# Question C: Onion Routing and Pseudonymity

Alice uses the TOR onion routing anonymity service to browse www.bob.example.com. She authenticates to the website using a pseudonym ("Anne") that she only uses when connecting to www.bob.example.com, and always uses TLS when connecting to the website. Eve compromises www.bob.example.com, and would like to know the real identity of "Anne". Name one strategy she could follow to link Alice's pseudonym back to her identity.

## Strategy to Link Pseudonym to Real Identity

One strategy Eve could employ to link Alice's pseudonym "Anne" to her real identity is through traffic correlation and timing analysis. Here's how this strategy could work:

1. **Traffic Correlation**: Eve can monitor the traffic entering and exiting the TOR network. By compromising www.bob.example.com, Eve can observe the timing and pattern of requests made by "Anne". She can then attempt to correlate these patterns with the exit nodes of the TOR network.

2. **Timing Analysis**: Eve can perform a timing analysis to match the timing of requests from "Anne" with the timing of Alice's entries into the TOR network. By analyzing the time it takes for data to travel through the TOR network and comparing it with the timing of requests to www.bob.example.com, Eve can attempt to identify the origin of the requests.

3. **Exit Node Monitoring**: Eve can monitor the exit nodes of the TOR network that are closest to www.bob.example.com. By observing the traffic patterns and timing, she can attempt to link the exit node traffic to the pseudonym "Anne".

4. **Data Leakage**: Eve can also look for any data leakage from Alice's browser or system that might reveal her real identity. This could include browser fingerprints, IP addresses, or other identifying information that might be inadvertently sent through the TOR network.

By combining these techniques, Eve can attempt to link Alice's pseudonym "Anne" to her real identity, despite the anonymity provided by the TOR network and the use of TLS for secure communication.