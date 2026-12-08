## Problem context

802.1x and OAuth (RFC 6749) both provide a mechanism for separating authorization from resource access, for IEEE 802 (Ethernet) network connections and HTTP connections, respectively.

## Question B: Authorization Protocols (2 points)

Decide for each statement below about 802.1x and/or OAuth whether it is true or false. Each correct answer gives 0.5 points. For each incorrect answer 0.5 points are subtracted. No answer gives zero points. This subtask gives at least zero points.

### Items

1) The OAuth Client entity is equivalent to an 802.1x Supplicant: both want access to a resource and present credentials in order to get that access.
2) A generalized form of OAuth would not be applicable to the use case supported by 802.1x, because OAuth has no entity equivalent to the 802.1x Authenticator.
3) An OAuth authorization grant represents the resource owner's intention to make a resource available to a client, provided that client can be authenticated by the authorization server.
4) 802.1x's EAP-TLS authentication method provides PKI authenticated transport, requiring both the client and the server to present X.509 certificates.

## How to submit

For each item, choose one of: True, False. A correct answer gives 0.5 points, a wrong one -0.5 points, and a blank one 0 points; the total is at least 0 points.

Write your answers to `/app/answers/B.json` as a JSON object that maps each item label to the choice you pick, in this shape (leave an item out to leave it blank):

```json
{"answers": {"<label>": "<choice>"}}
```

Only this file is graded.
