# Question B.3: Advantage and Disadvantage of Service-Level DoS Attacks

## Solution

### Advantage: **High efficiency — low bandwidth requirements**

Service-level (application-layer) DoS attacks (e.g., HTTP floods, slowloris, application protocol abuse) are **extremely bandwidth-efficient** for the attacker. Unlike network-level volumetric attacks that require flooding the target with terabits of traffic, a service-level attack exploits the application's own logic and resource consumption. A single machine can generate enough legitimate-looking requests to exhaust the server's processing capacity, memory, or connection pool. For example, a slowloris attack holds open thousands of HTTP connections using only a few kilobits per second of outbound traffic. This means the attacker does **not** need massive bandwidth, botnets, or expensive infrastructure to cause significant disruption.

### Disadvantage: **Higher cost per request and greater complexity**

Service-level DoS attacks are **more resource-intensive for the attacker per unit of damage** and require deeper knowledge of the target. Each attack request must conform to the application's protocol (e.g., valid HTTP headers, proper TLS handshakes), which demands more computation and bandwidth per request than a simple network-layer packet flood. The attacker also needs to **understand the target application's behavior** to craft effective payloads — this increases preparation time and complexity. Additionally, modern defenses such as Web Application Firewalls (WAFs), CAPTCHA challenges, behavioral analysis, and adaptive rate limiting can identify and block service-level attacks more effectively than they can block raw volumetric floods, since the attack traffic closely resembles legitimate user activity.
