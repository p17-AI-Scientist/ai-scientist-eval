The task: produce markdown answer for question F. Need to explain high-level security of Carter-Wegman MAC using PRF and epsilon-DUHF, handling two cases: new nonce and reused nonce. Provide rigorous reasoning, similar to exam.

We need to output file content only. So produce markdown.

Let's craft answer:

- Define scheme: Tag(K1,K2,N,M)=F(K1,N)+H(K2,M).

- Security: strong unforgeability under chosen-message and nonce queries. Consider adversary A making tag queries (N_i, M_i) and then outputs (N*, M*, t*). Two cases.

Case i: N* never queried. Then tag = F(K1,N*)+H(K2,M*). Since N* fresh, attacker hasn't seen F(K1,N*) value. So forging reduces to predicting PRF output at unseen point; by PRF security, advantage ≤ PRFadv_B plus negligible due to DUHF collision? Actually H part is known (since adversary can compute H(K2,·) only if knows K2; but K2 unknown; but they might have seen H(K2,M_i) for messages they queried). For fresh nonce, tag's unknown component is F(K1,N*). Even if they know H(K2,M*)? They have not seen K2, so they cannot compute H; but they may have seen H on other messages. Need to argue that even knowing H(K2,M_i) for other messages does not help predict H(K2,M*) beyond epsilon difference. With DUHF, distribution of H(K2,M*) is essentially uniform independent of previous values; difference between two hashes is unpredictable beyond epsilon. So overall forging probability bounded by PRF advantage + epsilon.

Case ii: N* used before, say N0. Then attacker knows tag t_i = F(K1,N0)+H(K2,M_i) for some message M_i. To forge another pair (N0, M*) they would need to output t* = F(K1,N0)+H(K2,M*). They already know F(K1,N0) = t_i - H(K2,M_i). However they don't know H(K2,M_i) nor H(K2,M*). But they can compute difference: t* - t_i = H(K2,M*) - H(K2,M_i). By DUHF property, the difference is unpredictable; probability that they guess correct tag is at most epsilon. Also PRF doesn't matter because same nonce so same PRF output cancels.

Thus overall advantage ≤ PRFadv + epsilon (or maybe 2*epsilon) plus negligible. Provide explanation.

Let's craft formal high-level reasoning.

Write answer in markdown with sections for case i, case ii, combine.

Ok.