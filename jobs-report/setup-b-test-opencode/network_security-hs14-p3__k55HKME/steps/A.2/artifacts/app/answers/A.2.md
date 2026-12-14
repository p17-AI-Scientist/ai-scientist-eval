# Answer A.2

**One advantage and one disadvantage of the described security arrangement (WPA/WPA2‑PSK → tunnel‑mode IPsec VPN → Skype end‑to‑end encryption).**

---

## Advantage: Defense‑in‑depth and compartmentalisation
- **Layered protection:**  Each protocol protects a different part of the communication stack.  
  - **WPA/WPA2‑PSK** secures the *radio link* against casual eavesdropping in the coffee‑shop environment.  
  - **IPsec (tunnel mode)** encrypts the traffic *between Alice’s device and the corporate network*, shielding all application data (including Skype) from the untrusted local network and any intermediate ISP.
  - **Skype’s own end‑to‑end encryption** protects the payload even if the VPN or Wi‑Fi layers are compromised, providing confidentiality for the call itself.
- **Compartmentalisation of keys:**  The three layers use independent keys (Wi‑Fi pre‑shared key, VPN SA keys, Skype session keys).  Compromise of any single key does **not** automatically expose the call content; an attacker would need to break *all* layers.  This greatly reduces the attack surface and limits the impact of a breach.
- **Policy compliance:**  Many enterprises require that all traffic to corporate resources travel over a VPN, regardless of the security of the local network.  The arrangement satisfies that policy while still allowing users to communicate over consumer services (Skype) with additional protection.

---

## Disadvantage: Performance overhead and latency
- **Multiple encrypt/decrypt operations:**  The data is encrypted three times (WPA, IPsec ESP, Skype).  Each encryption/decryption step adds CPU processing on both ends and increases packet size due to added headers, IVs, authentication tags, and padding.
- **Increased latency:**  For a real‑time voice/video call, added processing time and larger packets can cause noticeable jitter and delay, degrading call quality.  The Wi‑Fi link already introduces variable latency; the extra VPN encapsulation can exacerbate this.
- **Battery consumption on mobile devices:**  Repeated cryptographic work drains battery faster, which is a practical downside for a user working on a laptop in a coffee shop.
- **Potential MTU problems:**  Tunnel‑mode IPsec and WPA encryption add overhead; if the resulting packet exceeds the path MTU, fragmentation may occur, further hurting performance and possibly causing connectivity issues for latency‑sensitive applications like Skype.

---

**In summary, the arrangement provides strong, layered confidentiality (advantage) but at the cost of additional computational load and latency that can impair real‑time communication (disadvantage).**
