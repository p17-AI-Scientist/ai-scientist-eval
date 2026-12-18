

### 1. EtM (Encrypt-then-MAC)

**Key Generation:**  
$k_E \leftarrow \text{KGen}_E(); \quad k_M \leftarrow \text{KGen}_M(); \quad \text{return } (k_E, k_M)$

**Encryption $\text{Enc}_{\text{AE}}((k_E, k_M), m)$:**  
1. $c \leftarrow \text{Enc}_{k_E}(m)$  
2. $t \leftarrow \text{Tag}_{k_M}(c)$  
3. Output $(c, t)$

**Decryption $\text{Dec}_{\text{AE}}((k_E, k_M), (c, t))$:**  
1. If $\text{Vfy}_{k_M}(c, t) = 1$, output $m \leftarrow \text{Dec}_{k_E}(c)$.  
2. Otherwise, output $\perp$ (rejection).

**Description:**  
In Encrypt-then-MAC, the message is encrypted first using the symmetric encryption scheme. The resulting ciphertext $c$ is then used as the input to the MAC scheme to generate an authentication tag $t$. The receiver verifies the tag over the ciphertext before attempting decryption. This order is proven to yield a secure AE scheme when the underlying encryption is IND-CPA secure and the MAC is unforgeable under chosen-message attacks (EUF-CMA). By authenticating the ciphertext, EtM cleanly separates confidentiality and integrity without requiring the encryption scheme to provide any integrity guarantees.

---

### 2. MtE (Mac-then-Encrypt)

**Key Generation:**  
$k_E \leftarrow \text{KGen}_E(); \quad k_M \leftarrow \text{KGen}_M(); \quad \text{return } (k_E, k_M)$

**Encryption $\text{Enc}_{\text{AE}}((k_E, k_M), m)$:**  
1. $t \leftarrow \text{Tag}_{k_M}(m)$  
2. $c \leftarrow \text{Enc}_{k_E}(m \parallel t)$  *(where $\parallel$ denotes a fixed-length encoding and concatenation)*  
3. Output $c$

**Decryption $\text{Dec}_{\text{AE}}((k_E, k_M), c)$:**  
1. $(m, t) \leftarrow \text{Dec}_{k_E}(c)$  
2. If $\text{Vfy}_{k_M}(m, t) = 1$, output $m$.  
3. Otherwise, output $\perp$.

**Description:**  
In Mac-then-Encrypt, the MAC is computed directly over the plaintext $m$, and the concatenation of the plaintext and tag is encrypted. During decryption, the ciphertext is first decrypted to recover $(m, t)$, and only then is the MAC verified. Historically used in protocols like IPsec and TLS 1.0, this composition is generally discouraged for generic AE. Because decryption occurs before MAC verification, the encryption scheme must inherently resist ciphertext manipulation (i.e., provide INT-CTXT security), or it becomes vulnerable to attacks such as padding oracles.

---

### 3. E&M (Encrypt-and-MAC)

**Key Generation:**  
$k_E \leftarrow \text{KGen}_E(); \quad k_M \leftarrow \text{KGen}_M(); \quad \text{return } (k_E, k_M)$

**Encryption $\text{Enc}_{\text{AE}}((k_E, k_M), m)$:**  
1. $c \leftarrow \text{Enc}_{k_E}(m)$  
2. $t \leftarrow \text{Tag}_{k_M}(m)$  
3. Output $(c, t)$

**Decryption $\text{Dec}_{\text{AE}}((k_E, k_M), (c, t))$:**  
1. $m \leftarrow \text{Dec}_{k_E}(c)$  
2. If $\text{Vfy}_{k_M}(m, t) = 1$, output $m$.  
3. Otherwise, output $\perp$.

**Description:**  
In Encrypt-and-MAC, both the ciphertext and the MAC tag are computed independently and in parallel over the same plaintext. The receiver decrypts the ciphertext to obtain $m$, then verifies the MAC tag against $m$. This composition does not satisfy standard generic composition theorems for AE. It only yields an AE scheme if the underlying encryption scheme is already INT-CTXT secure (i.e., tamper-evident) in addition to being IND-CPA secure. Consequently, E&M is rarely used as a generic construction, though it appears in specific standardized modes where the block cipher mode inherently provides integrity.