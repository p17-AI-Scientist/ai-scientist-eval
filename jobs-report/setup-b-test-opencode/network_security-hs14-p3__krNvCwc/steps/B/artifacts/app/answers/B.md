# Answer to Question B

To increase SSH's resistance to password cracking attacks, the following strategies can be employed:

1. **Disable Password Authentication and Use Key-Based Authentication**:
   - **Strategy**: Disable password authentication and rely solely on key-based authentication.
   - **Reasoning**: Passwords can be guessed or cracked through brute-force attacks. Key-based authentication uses cryptographic keys, which are much more resistant to such attacks. By disabling password authentication, you eliminate the risk of password cracking entirely.

2. **Implement Fail2Ban**:
   - **Strategy**: Use Fail2Ban to monitor and ban IP addresses that exhibit malicious signs, such as too many password failures.
   - **Reasoning**: Fail2Ban is an intrusion prevention software that protects computer servers from brute-force attacks. It works by scanning log files and banning IPs that show malicious signs, such as too many password failures. This significantly reduces the likelihood of successful password cracking attacks by limiting the number of attempts an attacker can make.