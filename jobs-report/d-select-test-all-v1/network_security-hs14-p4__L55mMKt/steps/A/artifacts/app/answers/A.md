Segregating machines used mainly for Web browsing onto an RFC 1918 network address (private-use, e.g., 10.0.0.0/8) using NAPT (Network Address and Port Translation) does not fully prevent attacks against the browser. While NAPT provides a layer of security by hiding the internal network structure and limiting direct inbound access, it does not inherently protect against all types of attacks. Here's a detailed explanation:

1. **Limited Protection Against Outbound Threats**: NAPT primarily protects against inbound attacks by making it difficult for external entities to directly target internal machines. However, it does not prevent outbound attacks. If a user visits a malicious website, the browser can still be compromised through exploits, malware downloads, or phishing attacks.

2. **No Protection Against Web-Based Exploits**: Web browsers are frequently targeted by exploits that take advantage of vulnerabilities in browser software or plugins. These exploits can be delivered through malicious websites, advertisements, or compromised legitimate sites. NAPT does not mitigate these risks.

3. **Lack of Content Filtering**: NAPT does not filter or inspect the content being accessed by the browser. It only translates IP addresses and port numbers. Therefore, it cannot prevent access to malicious content or block malicious scripts and downloads.

4. **Potential for Internal Attacks**: If an internal machine is compromised, an attacker can use it as a pivot point to launch attacks against other internal machines. NAPT does not provide protection against internal threats.

5. **Dependency on Other Security Measures**: Effective protection against browser-based attacks requires a combination of security measures, including firewalls, intrusion detection systems (IDS), antivirus software, regular software updates, and user education. NAPT alone is not sufficient.

In conclusion, while NAPT provides some level of security by hiding the internal network structure, it does not effectively prevent attacks against the browser. A comprehensive security strategy is necessary to protect against the wide range of threats that target web browsers.