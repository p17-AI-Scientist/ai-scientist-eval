## Question C.1: Potential Attack Scenarios for https://www.x.com vs http://www.x.com

When accessing a secure website, the method of initial access—whether through `https://www.x.com` or `http://www.x.com`—can expose users to different types of attacks. Below is an analysis of one possible attack scenario for each method and the differences between them.

### Attack Scenario for Typing https://www.x.com

1. **Direct Access to TLS-Protected Page**: When a user types `https://www.x.com`, they are directly accessing the TLS-protected page. This method ensures that the connection is encrypted from the start, protecting the data transmitted between the user's browser and the server.

2. **Potential Attack - SSL Stripping**: Despite the direct use of HTTPS, an attacker could potentially perform an SSL stripping attack. In this attack, the attacker intercepts the connection and downgrades it to HTTP, exposing the user's data to eavesdropping. This can occur if the user is tricked into clicking on a malicious link or if the network is compromised.

3. **Mitigation**: To mitigate SSL stripping, banks and other secure websites should implement HTTP Strict Transport Security (HSTS). HSTS ensures that the browser always uses HTTPS, even if the user types `http://www.x.com`. This prevents attackers from downgrading the connection to HTTP.

### Attack Scenario for Typing http://www.x.com

1. **Redirection to TLS-Protected Page**: When a user types `http://www.x.com`, they are initially accessing the website over an unencrypted connection. However, the website immediately redirects them to `https://www.x.com`, ensuring that the connection is encrypted.

2. **Potential Attack - Man-in-the-Middle (MITM) Attack**: During the redirection process, an attacker could intercept the initial HTTP request and inject malicious content or redirect the user to a fake website. This can occur if the user is on a public Wi-Fi network or if the network is compromised.

3. **Mitigation**: To mitigate MITM attacks, banks and other secure websites should implement HSTS. HSTS ensures that the browser always uses HTTPS, even if the user types `http://www.x.com`. This prevents attackers from intercepting the initial HTTP request and injecting malicious content.

### Differences Between the Two Methods

- **Encryption from the Start**: Typing `https://www.x.com` ensures that the connection is encrypted from the start, while typing `http://www.x.com` initially accesses the website over an unencrypted connection. This difference can expose users to different types of attacks, such as SSL stripping and MITM attacks.

- **User Awareness**: Typing `https://www.x.com` requires the user to be aware of the need for a secure connection, while typing `http://www.x.com` relies on the website to redirect the user to a secure connection. This difference can affect the user's perception of security and their willingness to enter sensitive information.

In conclusion, while both methods ultimately lead to a TLS-protected page, the method of initial access can expose users to different types of attacks. Banks and other secure websites should implement HSTS to mitigate these attacks and ensure the security of their users' data.