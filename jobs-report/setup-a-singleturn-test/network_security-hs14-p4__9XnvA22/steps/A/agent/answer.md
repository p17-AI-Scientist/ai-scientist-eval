Segregating machines used mainly for Web browsing onto an RFC 1918 network address (private-use, e.g., 10.0.0.0/8) using NAPT (Network Address and Port Translation) does provide a level of security, but it does not completely prevent attacks against the browser. Here's why:

1. **Limited Exposure to Direct Attacks**: NAPT effectively hides the private IP addresses of the internal machines from the external network. This means that external entities cannot directly target these machines using their IP addresses. This helps prevent certain types of attacks, such as direct IP-based attacks.

2. **Prevention of IP Spoofing**: NAPT also helps prevent IP spoofing attacks, where an attacker tries to impersonate another device on the network. Since the private IP addresses are not exposed, it is harder for an attacker to spoof these addresses.

3. **Port-Based Filtering**: NAPT can also provide port-based filtering, allowing only specific types of traffic (e.g., HTTP, HTTPS) to pass through. This can help block malicious traffic on other ports.

However, NAPT does not provide complete protection against all types of attacks:

1. **Application-Layer Attacks**: NAPT operates at the network layer and does not provide protection against application-layer attacks. For example, if a user visits a malicious website, the browser can still be compromised by exploits that target vulnerabilities in the browser or its plugins.

2. **DNS-Based Attacks**: NAPT does not protect against DNS-based attacks, such as DNS spoofing or DNS cache poisoning. These attacks can redirect users to malicious websites.

3. **Malware and Exploits**: If a user downloads and executes malware, NAPT will not prevent the malware from infecting the system or communicating with its command and control servers, as long as the communication is allowed by the NAPT rules.

4. **Insider Threats**: NAPT does not protect against insider threats. If a user is already on the internal network, they can potentially launch attacks against other machines on the same network.

In conclusion, while NAPT provides a level of security by hiding internal IP addresses and providing port-based filtering, it does not completely prevent attacks against the browser. Additional security measures, such as using a firewall, intrusion detection/prevention systems, and keeping the browser and its plugins up-to-date, are necessary to provide comprehensive protection.
