# Answer to Question B.1

## Reason 1: DNS Amplification Attacks

DNS amplification attacks are a type of Distributed Denial of Service (DDoS) attack where attackers exploit open DNS resolvers to flood a target system with DNS response traffic. Here’s how it works:

1. **Open Resolver:** The enterprise's DNS resolver is open to the Internet, allowing recursive queries from any source.
2. **Spoofed Requests:** Attackers send DNS queries to the open resolver with a spoofed source IP address, making it appear as if the queries are coming from the target victim.
3. **Amplified Responses:** The resolver sends the DNS responses to the spoofed IP address (the victim), which can be much larger in size compared to the initial query.
4. **Flooding the Victim:** The victim is overwhelmed with a large volume of DNS responses, leading to a denial of service.

**Impact:**
This can lead to significant bandwidth consumption and degrade the performance of the target system, making it unavailable to legitimate users.

## Reason 2: Cache Poisoning

Cache poisoning occurs when an attacker introduces corrupt Domain Name System (DNS) cache data into a DNS name server, causing the name server to return an incorrect IP address. Here’s how it works:

1. **Open Resolver:** The enterprise's DNS resolver is open to the Internet, allowing recursive queries from any source.
2. **Spoofed Responses:** Attackers can send spoofed DNS responses to the resolver, which can then be cached.
3. **Corrupt Cache:** The resolver's cache is poisoned with incorrect IP addresses, leading to incorrect resolutions for legitimate queries.
4. **Redirection to Malicious Sites:** Users querying the resolver may be redirected to malicious sites without their knowledge.

**Impact:**
This can lead to users being redirected to phishing sites, malware distribution sites, or other malicious destinations, compromising their security and privacy.
