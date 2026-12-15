The user asks to write the answer to B.1 in markdown. Need to give two reasons why allowing recursive queries from the internet to a corporate resolver is a security problem, with explanations. Provide rigorous reasoning. Provide markdown file content. No extra text. Just the file content.

We must output the content for `/app/answers/B.1.md`. So just the markdown answer. Let's craft.

Potential reasons:

1. Amplification for DDoS attacks (resolver can be used as open resolver, used to amplify traffic and attack others). Also can be used for DNS reflection attacks.

2. Information leakage: internal network enumeration, revealing internal zone data, or can bypass security controls, allow attackers to probe internal DNS namespace, maybe conduct DNS rebinding, exfiltration.

Alternatively, using resolver for cache poisoning attempts, or reduce privacy because queries from internal clients go through external, considered cross-traffic.

Another reason: could be used for DNS tunneling to exfiltrate data.

Pick two reasons: (a) open resolver becomes source of amplification for DDoS attacks, (b) exposure of internal network information / ability to attack internal resources via DNS rebinding or internal name resolution, also potential for cache poisoning leading to malicious redirects.

We'll write rigorous explanation.

Let's output markdown.