# Question B.1 (1 point)

A compression bomb can be utilized in a **Denial of Service (DoS) attack**, specifically in a type of attack known as a **resource exhaustion attack**. Here's how it works:

## Compression Bomb
A compression bomb is a malicious file that appears to be a small, compressed file (e.g., a ZIP file) but contains a very large amount of data when decompressed. This is achieved by compressing a large file or set of files into a small archive.

## Resource Exhaustion Attack
In a resource exhaustion attack, the goal is to consume a significant amount of the target system's resources, such as CPU, memory, disk space, or network bandwidth, in order to degrade or disrupt the normal operation of the system. A compression bomb can be used to achieve this by:

1. **Sending the Compression Bomb**: The attacker sends the small compressed file to the target system. This file may be sent via email, uploaded to a website, or transmitted through some other means.
2. **Decompression**: When the target system attempts to decompress the file, it consumes a large amount of disk space and system resources. This can lead to the system running out of disk space, slowing down significantly, or even crashing.
3. **Resource Exhaustion**: The sudden and significant increase in resource usage can exhaust the system's resources, making it unavailable to legitimate users. This is the essence of a Denial of Service attack.

## Conclusion
A compression bomb is a powerful tool in a resource exhaustion DoS attack because it can cause a significant impact on the target system with a relatively small initial payload. This makes it an effective method for disrupting the normal operation of a system and denying service to legitimate users.