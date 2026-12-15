**Answer to Question B.1**

A **compression bomb** (often called a “zip bomb”) is employed in a **resource‑exhaustion denial‑of‑service attack**.  

When the victim system receives a seemingly innocuous compressed archive, it is forced to decompress the data before processing it (e.g., during virus‑scanning, email attachment handling, or file upload).  A compression bomb is crafted so that a very small compressed size expands to an astronomically larger amount of raw data—often gigabytes or even terabytes.  

During decompression the following resources are consumed:

| Resource | How the bomb exhausts it | Effect on the service |
|----------|--------------------------|-----------------------|
| **CPU**  | The decompression algorithm must process a huge number of data blocks, causing extreme CPU load. | The server cannot service legitimate requests. |
| **Memory** | If decompression is performed in memory (or buffers are allocated), the process quickly exceeds available RAM. | The process is terminated or the system swaps, dramatically slowing all services. |
| **Disk/Storage** | The expanded data is written to temporary storage or the final destination, filling up the filesystem. | Subsequent legitimate writes fail, leading to service interruption. |

Because the attack targets the **availability** of the system by draining its computational, memory, or storage resources, it is classified as a **resource‑exhaustion DoS attack** (sometimes referred to as an **application‑layer DoS** or **storage‑exhaustion attack**).  

Thus, a compression bomb is a tool used to launch a **resource‑consumption denial‑of‑service attack**.
