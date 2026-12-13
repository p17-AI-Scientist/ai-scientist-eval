Allowing recursive queries to an enterprise's DNS resolver from the Internet creates several security issues. Here are two significant reasons why this is problematic:

1. **Amplification Attacks (DNS Amplification DDoS):**
   - DNS recursive resolvers are designed to handle large responses, often much larger than the initial query.
   - Attackers can exploit this by sending small, spoofed queries to the open resolver with the source IP address of the intended victim.
   - The resolver then sends large responses to the victim's IP address, amplifying the volume of traffic directed at the target.
   - This can overwhelm the victim's network or services, leading to a denial of service.

2. **Cache Poisoning:**
   - When a resolver accepts queries from the Internet, it becomes more vulnerable to cache poisoning attacks.
   - An attacker can send forged responses to the resolver's queries, potentially poisoning its cache with incorrect DNS data.
   - This can redirect the enterprise's users to malicious websites, intercept communications, or facilitate other attacks.
   - Once the cache is poisoned, all users relying on that resolver (both internal and external) may be affected.