

A compression bomb is utilized in a **Resource Exhaustion** denial of service attack (specifically targeting **CPU** and **Memory** resources).

**Reasoning:**

1.  **Definition:** A compression bomb (often referred to as a "zip bomb") is a file designed with an extremely high compression ratio. This allows a small file (e.g., a few kilobytes) to expand into a massive amount of data (e.g., gigabytes or terabytes) when decompressed.

2.  **Mechanism:** When a target system (such as a mail server, cloud storage service, or client application) attempts to process, read, or decompress this file, the application logic initiates the expansion process.

3.  **Resource Consumption:**
    *   **CPU Exhaustion:** The decompression algorithm requires a significant number of computational steps. The CPU is heavily utilized to decode the data, leading to a spike in CPU usage.
    *   **Memory/Disk Exhaustion:** The system must allocate a vast amount of RAM or disk space to store the uncompressed output.

4.  **Conclusion:** Because the attack relies on consuming internal system resources (processing power and storage) to a point where the system is no longer able to handle legitimate traffic, it is classified as a **Resource Exhaustion** attack. Unlike volumetric attacks that target network bandwidth, a compression bomb targets the processing capability and storage limits of the application layer.