# Question C: Onion Routing and Pseudonymity

## Strategy to Link Alice's Pseudonym to Her Identity

One strategy Eve could follow to link Alice's pseudonym "Anne" to her identity involves exploiting the timing and content of Alice's interactions with www.bob.example.com. Here's a detailed strategy:

1. **Traffic Correlation Attack:**
   - Eve, having compromised www.bob.example.com, can monitor the timing and volume of Alice's interactions with the website.
   - She can then attempt to correlate this timing with external observations. For example, Eve could observe Alice's real-world activities or other online behaviors that are temporally correlated with her interactions as "Anne".
   - By analyzing the patterns and timing of Alice's actions, Eve can infer connections between her pseudonym and her real identity.

2. **Content Analysis:**
   - Eve can analyze the content of Alice's interactions on www.bob.example.com. If Alice uses unique phrases, references specific personal information, or engages in activities that are distinctive to her, Eve can use this information to build a profile.
   - This profile can then be cross-referenced with other data sources to identify Alice's real identity. For instance, if Alice discusses specific events or topics that are unique to her, Eve can use this information to narrow down the possibilities.

3. **Exploiting TLS Session Information:**
   - Although Alice uses TLS for secure communication, Eve can still gather metadata such as the timing of sessions, the duration of connections, and the frequency of interactions.
   - This metadata can be used to create a behavioral profile that can be matched with Alice's real-world activities or other online behaviors.

4. **Social Engineering:**
   - Eve could use the information gathered from Alice's interactions as "Anne" to craft targeted social engineering attacks. For example, she could send messages or create scenarios that encourage Alice to reveal more personal information, thereby linking her pseudonym to her real identity.

By combining these strategies, Eve can increase the likelihood of successfully linking Alice's pseudonym "Anne" to her real identity, despite the protections offered by TOR and TLS.