

**Answer:**
A compression bomb is utilized in a **resource exhaustion** DoS attack, specifically classified as a **decompression bomb attack** (often referred to as a zip bomb attack).

**Reasoning:**
1. **Mechanism**: A compression bomb is a maliciously crafted file designed to be extremely small in its compressed form but to expand to an enormous size when decompressed (e.g., a 42 KB file expanding to petabytes).
2. **Resource Consumption**: When a target system processes, validates, or decompresses the file, it is forced to allocate massive amounts of **disk space, memory (RAM), or CPU cycles** to accommodate the inflated data.
3. **DoS Impact**: This sudden, unbounded consumption of critical system resources exhausts the server's capacity to handle legitimate traffic, causing the service to become unavailable or crash.
4. **Classification**: This is categorized as an **application-layer DoS** attack. Unlike network-layer floods that saturate bandwidth, compression bombs exploit the resource-intensive logic of specific application components (e.g., email attachment filters, file upload services, or archive extractors), making them highly efficient at causing outages with minimal network footprint.