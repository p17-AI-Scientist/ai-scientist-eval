We need answer Q3 only? The prompt says Question 3, write to /app/answers/3.md. Need exact content. Need answer with two reasons why greylisting still effective. Rigorous reasoning. Must reply only content of answer file. Need include explanation. Points 3. Two possible reasons.

Need think: greylisting effective despite being simple/old. Reasons:
1. Spam economics: spammers send huge volumes with minimal per-message cost; retrying requires maintaining state/queue per triplet, waiting, and resending, increasing resource costs and reducing throughput. Many spam campaigns are one-shot, use botnets whose IPs may be short-lived/blacklisted, or don't handle temporary failures. Even if easy in principle, at scale it's costly; marginal spam less profitable. Also legitimate MTAs already implement retry queues, so cost asymmetrical.
2. Temporal/behavioral signal and low false positive/cost: It exploits SMTP protocol requirement and differentiates on retry behavior; it's cheap to deploy, requires no content inspection, no user tuning, and complements other filters. It delays only first contact and whitelists triplets, so overhead small. Also spambots often cannot retry from same IP/triplet due to dynamic IP churn or NAT; state must persist. It also imposes delay that can outlast spam campaign or IP reputation window. Maybe "network-level diversity": triplets are specific, so spammer must retry per recipient, not just per message; for large recipient lists, greylisting forces retry for each recipient triplet, multiplying cost. That's a strong reason.

Need answer with two reasons. "In my opinion" maybe phrase. Need rigorous reasoning. Let's craft concise but complete. Maybe mention two possible reasons:
- Asymmetric cost / economics of spam: retry requires state and waiting; spam is volume business; even small per-message overhead matters. Retrying per recipient triplet, maintaining queues, same IP/MAIL FROM/RCPT TO; botnet IPs may change. Spam campaigns short-lived.
- It targets a behavior that legitimate MTAs already implement, so low collateral and cheap; no content analysis; first-contact delay and whitelisting; complements other filters; spammers can't easily fake retry without cost and it doesn't depend on content obfuscation. Also it remains effective because many spam senders are not full SMTP implementations (botnet malware, web scripts) and don't retry.

Need maybe "still effective" relate to current spam: bulk spam often uses compromised hosts / botnets with limited persistence, or spam-as-a-service with low retry. But modern spammers can retry. Still effective due to cost and low deployment overhead. Good.

Need only answer file content. No extra. Markdown. Use headings? fine. Must answer exactly. Ensure no mention cannot run tools. Use LaTeX/Unicode okay. Final only content.

Need decide if include "Question 3" title? Answer file can include title. The instructions ask exact content of answer file. We'll produce Markdown with two reasons. Maybe explicit "Two reasons". Rigorous reasoning. Oververbosity 5. Good.

Need include "I think" etc. Points.

Let's write:

Greylisting remains effective primarily because it makes spam economically unattractive rather than impossible.

1. Asymmetric retry cost. Legitimate MTAs already have persistent queues and retry on 4xx; spammers must implement equivalent state per greylisting triplet (source IP, MAIL FROM, RCPT TO), wait prescribed time, and resend. For bulk campaigns this multiplies work by number of recipients, consumes queue/storage/time, and reduces throughput. Many spam sources are short-lived compromised hosts, botnet nodes with changing IPs, or simple scripts that do not retry. Even if some can retry, the added cost and delay lowers profit, so campaigns skip greylisted targets.

2. Low cost and low collateral/false-positive rate, plus complementarity. Greylisting is simple, stateless-ish? actually stateful but cheap, no content inspection, no user configuration. It only delays first contact from unknown triplets and then whitelists; legitimate mail is delayed at most once. It is orthogonal to content filters and blocklists, so it catches spam that evades those, and spammers cannot easily defeat it by obfuscating content. Because it relies on a protocol-level behavior (retry after temporary failure) rather than on heuristics or signatures, it does not decay as spam content changes.

Need mention "two possible reasons". Good. Ensure "stateless-ish" avoid incorrect. Use "state is small". Good.

Need final.