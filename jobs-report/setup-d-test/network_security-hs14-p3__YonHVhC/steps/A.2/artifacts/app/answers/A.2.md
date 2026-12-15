# Answer to Question A.2

**Advantage:** *Defense‑in‑depth – layered confidentiality*  

- The three independent encryptions (WPA/WPA2 at the link layer, IPsec in tunnel mode at the network layer, and Skype’s own end‑to‑end encryption at the application layer) mean that an attacker would have to break **all** of them to obtain the clear‑text voice/video payload.  
- Even if the Wi‑Fi password were discovered (compromising WPA) or the corporate VPN were breached (compromising IPsec), the Skype payload would remain unreadable because it is still protected by Skype’s own encryption.  
- This layered approach therefore provides strong confidentiality and mitigates the impact of a single point of failure.

---

**Disadvantage:** *Performance and complexity overhead*  

- Each encryption layer adds processing (CPU for cryptographic operations) and extra packet headers.  
- The combined overhead increases latency and reduces throughput, which can be noticeable for real‑time media such as a Skype call.  
- Moreover, the multiple layers make troubleshooting harder (e.g., distinguishing whether packet loss is caused by the Wi‑Fi link, the VPN tunnel, or the Skype application).  
- In environments with limited resources (e.g., mobile devices or congested Wi‑Fi), this overhead can degrade the user experience.

---

**Conclusion**

The arrangement delivers strong security through defense‑in‑depth, but it does so at the cost of additional computational load, latency, and operational complexity.
