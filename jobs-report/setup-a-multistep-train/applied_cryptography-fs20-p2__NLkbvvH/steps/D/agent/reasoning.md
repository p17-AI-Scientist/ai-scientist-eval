We need to write a sketch proof that EtM (Encrypt-then-MAC) is generically secure as an AE scheme, stating assumptions. Provide a proof outline: show IND-CPA and INT-CTXT.

Assumptions: encryption IND-CPA, MAC strongly unforgeable (EUF-CMA) maybe also or just UNF-CMA? For EtM to get IND-CCA (AE), need MAC be UF-CMA (strong). Actually the classic result: EtM gives IND-CPA + INT-CTXT if Enc is IND-CPA and MAC is UF-CMA (or stronger). Need to show confidentiality and integrity.

We should sketch reduction: IND-CPA: adversary distinguishing messages reduces to breaking either IND-CPA of encryption or forging MAC (i.e., producing a valid tag for a ciphertext not seen before). For IND-CPA the MAC does not matter because tag is attached; but we can argue that advantage of IND-CPA adversary is bounded by sum of IND-CPA advantage of encryption plus MAC forgery advantage (negligible). For INT-CTXT: adversary producing a new ciphertext passes verification implies forging MAC, because decryption verifies tag before decrypting; if they produce new ciphertext that verifies, they must produce a tag for that ciphertext not seen before (or they could reuse an old ciphertext but that's not a new one). Therefore they break MAC unforgeability.

Thus EtM yields IND-CCA. Provide reduction.

Write in markdown with LaTeX.

Let's craft answer.