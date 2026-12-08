We need answer B.1. Need write markdown file content. Need two reasons why open recursive resolver is security problem. Need rigorous reasoning. Let's craft concise but enough. Reasons: amplification/reflection DDoS using resolver; cache poisoning / attack surface; information disclosure / privacy; abuse of resources; bypassing internal controls; legal/reputational. Need two reasons explain.

Need output only file content Markdown. Let's produce. Ensure answer to /app/answers/B.1.md but we just reply content. Need exact content. Include two reasons. Maybe mention DNSSEC? No.

Let's write with headings. Two reasons:
1. DNS amplification/reflection attacks: attacker spoofs source IP of victim and sends recursive queries to resolver. Resolver sends large responses to victim; amplification factor; enterprise bandwidth/resources consumed, participates in DDoS, reputational/legal.
2. Cache poisoning and abuse of recursive resolution: external clients can force resolver to query arbitrary domains, increasing attack surface; can exploit resolver to reach internal zones? Actually recursion from Internet allows external attackers to use resolver as proxy, possibly resolving internal names if resolver has access? Need be careful: recursion doesn't necessarily expose internal data, but can be used to enumerate/cache poison and bypass network egress controls. Also cache pollution, resource exhaustion. Need explain.

Could also mention "open resolver can be used to bypass firewall/egress policies" as second. But cache poisoning is good. Need two reasons. Let's ensure rigorous. Maybe mention if resolver only answers internal clients, external cannot influence cache. External can send queries to malicious authoritative servers that return forged/large data, exploit vulnerabilities, populate cache. Cache poisoning can redirect internal users. Also resource exhaustion.

Need answer maybe 2 points. Let's produce final.