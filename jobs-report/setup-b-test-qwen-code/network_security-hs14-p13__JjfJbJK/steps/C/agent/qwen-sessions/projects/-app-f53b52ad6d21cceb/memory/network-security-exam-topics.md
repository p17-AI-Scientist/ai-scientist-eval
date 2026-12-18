---
name: Network Security exam topics covered
description: Document of topics covered in the Network Security exam: authentication protocols (weak vs strong, MFA, FIDO2), authorization protocols (802.1x/EAP-TLS and OAuth 2.0), and anonymity networks (TOR, traffic correlation deanonymization).
type: project
category: project
keywords:
  - "network security exam"
  - "authentication MFA"
  - "802.1x OAuth"
  - "TOR deanonymization"
  - "FIDO2 WebAuthn"
usage_scenarios:
  - "Referencing what the Network Security exam covers"
  - "Preparing similar security protocol questions"
  - "Understanding student's course material scope"
---

The current Network Security exam covers three main topics:

1. **Authentication** — Weak authentication (single factor, e.g., static password) vs. strong authentication (multi-factor, e.g., password + FIDO2 hardware key). Key distinction: strong requires ≥2 independent factors from {know, have, are}, increasing adversarial effort multiplicatively.

2. **Authorization Protocols** — 802.1x (supplicant, authenticator, authentication server; EAP-TLS with mutual X.509) and OAuth 2.0 RFC 6749 (Client ↔ Supplicant equivalence, authorization grants, resource owner authorization).

3. **Anonymity Networks** — TOR onion routing and deanonymization via end-to-end traffic correlation attacks: exploiting preserved packet timing and size metadata across TOR circuits despite TLS and layered encryption.
