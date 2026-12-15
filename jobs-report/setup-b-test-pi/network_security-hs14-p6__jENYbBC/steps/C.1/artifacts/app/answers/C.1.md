When typing `https://www.x.com` directly into the browser, the connection is immediately established using TLS, ensuring that all data transmitted between the client and the server is encrypted. This provides a secure channel from the outset, protecting the user's data from eavesdropping and tampering.

In contrast, when typing `http://www.x.com`, the initial connection is unencrypted. Although the bank's website immediately redirects the user to `https://www.x.com`, there is a brief period during which the communication is not protected by TLS. This vulnerability can be exploited in several ways:

1. **Man-in-the-Middle (MITM) Attacks**: An attacker can intercept the initial unencrypted HTTP request and redirect the user to a malicious website that mimics the bank's login page. This can be done by exploiting network vulnerabilities or using techniques like DNS spoofing. Once the user enters their credentials on the fake site, the attacker can capture them.

2. **Session Hijacking**: During the brief unencrypted period, an attacker can inject malicious scripts or redirect the user to a different site before the TLS connection is established. This can lead to session hijacking, where the attacker takes over the user's session after the TLS connection is established.

3. **SSL Stripping**: An attacker can perform an SSL stripping attack, where they downgrade the user's connection from HTTPS to HTTP. This can be done by intercepting the initial HTTP request and modifying it to prevent the redirection to HTTPS. The user may not notice the lack of encryption, leading to the transmission of sensitive information over an unencrypted channel.

By typing `https://www.x.com` directly, the user ensures that the TLS connection is established from the beginning, mitigating the risk of these attacks. This practice is crucial for protecting sensitive information, such as login credentials, from being intercepted or tampered with.