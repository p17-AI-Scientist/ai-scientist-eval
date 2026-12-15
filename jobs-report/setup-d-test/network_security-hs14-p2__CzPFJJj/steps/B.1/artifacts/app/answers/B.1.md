# Answer B.1

A **compression bomb** is a specially crafted archive that is extremely small in its compressed form but expands to an enormous amount of data when decompressed.  When a victim system automatically decompresses such a file, it quickly exhausts critical resources such as **disk space, memory, or CPU time**.

Therefore, a compression bomb is used in a **resource‑exhaustion (or storage‑exhaustion) denial‑of‑service attack**.  The attack overwhelms the target by forcing it to allocate far more resources than are available, causing the service to become unavailable or to crash.
