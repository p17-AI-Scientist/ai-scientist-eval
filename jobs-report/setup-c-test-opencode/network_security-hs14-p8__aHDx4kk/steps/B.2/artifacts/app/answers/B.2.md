### Question B.2: Attack Vector for Tricking Clients into Using a Malicious DNS Server

1. **DNS Spoofing (Cache Poisoning)**:
   - **Explanation**: DNS spoofing involves injecting false information into the DNS resolver's cache, causing it to return an attacker-controlled IP address instead of the legitimate one. This can be achieved by exploiting vulnerabilities in the DNS protocol or by manipulating the cache through forged DNS responses.
   - **Attack Vector**: An attacker can send forged DNS responses to the resolver, which can then be cached and served to other clients. This can redirect users to malicious websites or disrupt legitimate services.