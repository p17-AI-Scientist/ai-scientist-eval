Segregating machines used mainly for Web browsing onto an RFC 1918 network address (private-use, e.g., 10.0.0.0/8) using NAPT (Network Address and Port Translation) does provide a level of security, but it does not completely prevent attacks against the browser. Here's why:

1. **Limited Exposure to Direct Attacks**: NAPT effectively hides the private IP addresses of the internal machines from the external network. This means that external entities cannot directly target these machines using their IP addresses. This helps prevent certain types of attacks, such as direct IP-based attacks.

2. **Prevention of IP Spoofing**: Since the private IP addresses are not routable on the public internet, it becomes difficult for attackers to spoof these addresses in their attack packets. This adds a layer of protection against IP spoofing attacks.

3. **Reduction of Attack Surface**: By segregating machines used for Web browsing, the attack surface is reduced. If these machines were on the public network, they would be more exposed to a wider range of potential threats.

However, NAPT does not prevent all types of attacks against the browser:

1. **Application Layer Attacks**: NAPT operates at the network layer and does not provide protection against application layer attacks. For example, if a user visits a malicious website, the browser can still be exploited through vulnerabilities in the browser software or its plugins. These attacks occur at the application layer and are not mitigated by NAPT.

2. **DNS-Based Attacks**: Even with NAPT, DNS queries and responses must still be allowed through the firewall. This can be exploited through DNS-based attacks, such as DNS spoofing or cache poisoning, which can redirect users to malicious websites.

3. **Malware and Exploits**: If a user downloads and executes malware through the browser, NAPT will not prevent the malware from infecting the system. Once the malware is executed, it can communicate with its command and control servers through the NAPT device, as long as the necessary ports and protocols are allowed.

4. **Zero-Day Exploits**: NAPT does not provide protection against zero-day exploits, which are attacks that target unknown vulnerabilities in the browser or its plugins. These exploits can bypass any network-layer protections.

In conclusion, while NAPT provides some level of security by hiding internal IP addresses and reducing the attack surface, it does not effectively prevent all types of attacks against the browser. Additional security measures, such as using secure browsing practices, keeping the browser and its plugins up-to-date, using antivirus software, and employing application-layer firewalls or web application firewalls, are necessary to provide comprehensive protection against browser-based attacks.
