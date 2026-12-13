Segregating machines used mainly for Web browsing onto an RFC 1918 network address (private-use, e.g., 10.0.0.0/8) using Network Address and Port Translation (NAPT) does provide a level of security, but it does not completely prevent attacks against the browser. Here's a detailed explanation:

1. **Limited Exposure to Direct Attacks**: By placing machines on a private network and using NAPT, the machines are not directly exposed to the public internet. This means that external entities cannot directly target the private IP addresses of these machines. This reduces the attack surface and makes it harder for attackers to initiate direct attacks.

2. **Mitigation of Certain Attack Vectors**: NAPT can help mitigate certain types of attacks, such as those that rely on direct IP addressing. For example, it can prevent attackers from sending malicious packets directly to the browser's IP address. This can help protect against some forms of Denial of Service (DoS) attacks and other network-based attacks.

3. **Indirect Attacks Still Possible**: However, NAPT does not prevent all types of attacks. Web browsers can still be compromised through indirect means. For instance, malicious websites can serve exploit code that targets vulnerabilities in the browser or its plugins. Once a user visits a malicious site, the attack occurs at the application layer, bypassing the network-level protection provided by NAPT.

4. **Phishing and Social Engineering**: NAPT does not protect against phishing attacks or social engineering. Users can still be tricked into downloading and executing malicious software, or into revealing sensitive information. These attacks exploit human behavior rather than network vulnerabilities.

5. **Internal Threats**: NAPT does not protect against internal threats. If an attacker gains access to the internal network, they can target the browsers directly, regardless of the private IP addressing scheme.

6. **Configuration and Maintenance**: The effectiveness of NAPT also depends on proper configuration and maintenance. Misconfigurations can introduce vulnerabilities that attackers can exploit. Regular updates and patches are necessary to address new vulnerabilities in the browser and the network infrastructure.

In conclusion, while segregating machines onto an RFC 1918 network address using NAPT provides a layer of security by reducing direct exposure to the internet, it does not completely prevent attacks against the browser. Additional security measures, such as regular software updates, secure browsing practices, and the use of antivirus and anti-malware software, are necessary to comprehensively protect against browser-based attacks.