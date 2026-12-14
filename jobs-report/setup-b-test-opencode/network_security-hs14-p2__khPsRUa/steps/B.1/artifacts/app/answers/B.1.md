# Denial of Service Exam Answers

## Question B.1: Compression Bomb

A compression bomb can be utilized in a **Denial of Service (DoS) attack**, specifically in a **resource exhaustion attack**. Here's a detailed explanation:

1. **Definition of a Compression Bomb**: A compression bomb is a malicious file that appears to be small in size but expands significantly when decompressed. This is typically achieved by compressing a large file multiple times, creating a highly compressed archive that is deceptively small.

2. **Mechanism of Attack**: The attacker sends the compression bomb to the target system. When the target system attempts to decompress the file, it consumes a large amount of system resources, such as CPU, memory, and disk space. This can lead to the system becoming unresponsive or crashing.

3. **Resource Exhaustion**: The primary goal of a compression bomb in a DoS attack is to exhaust the system's resources. By consuming a significant portion of the system's CPU and memory, the attack can render the system unable to handle legitimate requests, effectively denying service to legitimate users.

4. **Impact**: The impact of a compression bomb attack can be severe. It can cause system slowdowns, crashes, and even data loss. In a networked environment, the attack can propagate to other systems, causing widespread disruption.

5. **Mitigation**: To mitigate the risk of compression bomb attacks, systems can implement file size limits, monitor for unusual file decompression patterns, and use intrusion detection systems to identify and block malicious files.

In summary, a compression bomb is a powerful tool in a DoS attack, particularly in resource exhaustion attacks, where the goal is to overwhelm the target system's resources and deny service to legitimate users.