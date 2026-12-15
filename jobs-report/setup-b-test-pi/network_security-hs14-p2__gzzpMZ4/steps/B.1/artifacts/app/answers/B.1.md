## Question B.1: Denial of Service

A compression bomb can be utilized in a **Denial of Service (DoS) attack**, specifically in a **resource exhaustion attack**. A compression bomb is a malicious file that appears to be a small, compressed file (e.g., a ZIP file) but contains a very large amount of data when decompressed. When a victim opens the compressed file, the system resources required to decompress the file can overwhelm the system, leading to a denial of service.

The attack works as follows:

1. **Creation of the Bomb**: The attacker creates a file that contains a large amount of data compressed into a small size. This is often done by compressing a large file multiple times, creating layers of compression.

2. **Delivery**: The attacker sends the compressed file to the victim, often disguised as an innocent attachment in an email or uploaded to a service.

3. **Decompression**: When the victim opens the file, the system attempts to decompress it. The decompression process requires significant CPU and memory resources.

4. **Resource Exhaustion**: The system resources are exhausted as the file decompresses, leading to a slowdown or crash of the system. This denial of service can affect not only the victim's machine but also other systems on the network if the attack is severe enough.

By utilizing a compression bomb, an attacker can effectively disrupt the normal operation of a system or network, making it a powerful tool in a DoS attack.