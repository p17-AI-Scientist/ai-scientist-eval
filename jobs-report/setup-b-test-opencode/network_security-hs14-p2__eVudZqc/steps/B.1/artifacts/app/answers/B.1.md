### Question B.1: Denial of Service

A compression bomb can be utilized in a **Denial of Service (DoS) attack**, specifically in a type of attack known as a **resource exhaustion attack**.

**Explanation**:

A compression bomb is a malicious file that appears to be a small, compressed file (such as a ZIP file) but contains a large amount of data when decompressed. When a victim opens the file, the system attempts to decompress it, consuming a significant amount of CPU and memory resources. This can lead to the system becoming unresponsive or crashing, effectively denying service to legitimate users.

The key aspects of this attack are:

1. **Resource Exhaustion**: The decompression process consumes a large amount of system resources, such as CPU and memory, which can overwhelm the system.
2. **Amplification**: The compressed file is small in size, making it easy to transmit, but it expands significantly upon decompression, amplifying the impact on the system.
3. **Denial of Service**: The excessive resource consumption can lead to the system becoming unresponsive or crashing, denying service to legitimate users.

**Conclusion**:

A compression bomb is a tool that can be utilized in a **resource exhaustion Denial of Service (DoS) attack**.