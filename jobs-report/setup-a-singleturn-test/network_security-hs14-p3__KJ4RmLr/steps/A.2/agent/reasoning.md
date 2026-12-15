We need to answer question A.2: Advantage and disadvantage of this arrangement.

Arrangement: Alice uses WiFi with WPA password (WPA-PSK probably), connects via corporate VPN using tunnel-mode IPsec, then Skype call (presumably using its own encryption). So overall: WiFi encryption, IPsec encryption, Skype encryption.

Advantage: multiple layers of encryption providing defense in depth; VPN ensures corporate network security and remote access; protects data from local network eavesdroppers; allows secure access to corporate resources; also anonymity from local network.

Disadvantage: overhead and latency due to double encryption; complexity; potential performance degradation; also reliance on trusting the corporate VPN may cause privacy concerns; also if one layer compromised, still maybe safe but complexity. Or disadvantage: use of WiFi WPA with pre-shared key may be weak; or using multiple encryptions can cause MTU fragmentation, reduce throughput.

We'll give one advantage and one disadvantage with reasoning.

Provide answer in /app/answers/A.2.md with markdown.

Let's draft.