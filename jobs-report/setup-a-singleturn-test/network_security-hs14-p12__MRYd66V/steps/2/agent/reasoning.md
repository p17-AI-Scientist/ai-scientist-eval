The task: answer question 2 about spammer circumvention of greylisting, in Markdown. Provide rigorous reasoning. Must output file content only.

Write answer: explain how spammer could avoid greylisting: using pre-emptive whitelisting, using large botnets with many IPs, using same IP for long time, using misconfiguration, using "backscatter" or sending during initial connection with a temporary failure and then continue? Actually greylisting works by temporary reject the first delivery attempt from new triplet (IP, sender, recipient). Legit senders usually retry after delay; spam software may not. Spammer can circumvent by:

- Using large distributed IP pool (botnet) so each IP is new but the triple repeats? Actually greylisting tracks IP, so each new IP would be considered new, but they can reuse same IP for many attempts? Spammer can use fixed IP servers that honor retries.

- Implement proper retry behavior in spam software.

- Use whitelisted IPs, authenticated SMTP, known safe domains.

- Use "shotgun" approach: send same message from many IPs to circumvent triage: each IP will have to wait but they can send many attempts; but for greylisting they'd need to wait each IP.

- Some spammers can pre-populate greylist cache (by sending a "probe" email from same IP/recipient before main spam campaign), effectively 'training' the greylist.

- Using "backscatter" to legitimate servers that accept temporarily? Hmm.

Need rigorous reasoning.

Write answer in markdown.

Let's produce.