# Answer to Question A.2

## Advantage: Defense in Depth (Layered Security)

The arrangement provides **defense in depth**: even if one security layer is compromised, the remaining layers still protect the content. Specifically, an adversary such as Eve must break **all three** encryption layers — WPA on the wireless link, IPsec ESP on the network layer, and Skype's end-to-end application-layer encryption — to recover the plaintext media. If Eve obtains the WPA passphrase (e.g., from the barista), she can capture over-the-air frames, but she still faces IPsec-encrypted packets whose inner content remains opaque. Even if the IPsec implementation were flawed and the inner packet were recovered, Skype's own encryption would still protect the media stream. This multi-layered protection means no single point of failure leads to complete exposure of the communication.

## Disadvantage: Performance Overhead and Latency

The arrangement incurs **significant performance overhead** due to triple encryption/decryption. Every Skype packet must be:

1. Encrypted by Skype (application layer),
2. Encapsulated and encrypted again by IPsec ESP (network layer),
3. Encapsulated and encrypted once more by WPA CCMP (data link layer).

On the receive side, the reverse applies: each layer must decrypt before passing the payload up. This triple processing adds measurable **CPU utilization** and **latency** on Alice's laptop, which is particularly impactful on battery-powered devices and on congested links. The overhead is exacerbated because IPsec tunnel mode adds a full outer IP header and ESP trailer (padding, integrity data), increasing per-packet size and thus airtime on the WiFi link — potentially reducing throughput and increasing jitter, which is detrimental to real-time media like Skype calls.
