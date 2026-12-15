We need to produce answer file for B.2, markdown answer. Provide one attack vector, e.g., DHCP spoofing / rogue DHCP server assigning malicious DNS server to clients (DNS hijack). Or ARP poisoning redirecting DNS queries via DNS amplification? The question: "How can clients belonging to the same subnetwork as the attacking host be tricked into using a malicious DNS server? Give one attack vector and explain."

So answer: rogue DHCP server (DHCP spoofing) or DNS cache poisoning via MITM (e.g., ARP poisoning enabling spoofed DNS responses). But simpler: DHCP starvation then rogue DHCP server.

Provide rigorous reasoning: explain how attacker on same LAN can send DHCP Offer with DNS server option pointing to malicious DNS server. Clients accept because they think it's authoritative, will configure that DNS server, leading to redirection. Also mention that many OS accept first DHCP offer, etc.

Will write answer in markdown.

