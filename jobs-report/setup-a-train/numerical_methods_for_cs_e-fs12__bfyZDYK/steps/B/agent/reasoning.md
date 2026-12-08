We need answer B only? Need infer from prior? User asks exam, now Question B. Need write complete answer to /app/answers/B.md. We reply exact content for B.md. Need provide Matlab function mateqsolve(A,S) computes solution of (5). Need consider from A: solution positive diagonal: X = R_A^{-1} R_S where A=R_A'R_A, S=R_S'R_S Cholesky. In Matlab chol returns upper triangular R with A=R'*R. So:
function X = mateqsolve(A,S)
    RA = chol(A);
    RS = chol(S);
    X = RA \ RS; % since solve RA X = RS; RA upper triangular, yields upper triangular? Need check X = RA^{-1} RS upper triangular as product of upper triangulars.
end
Need rigorous reasoning. But possible issue: chol in MATLAB returns upper triangular satisfying A = R'*R? Yes MATLAB chol(A) returns upper triangular R such that A = R'*R if A is SPD. Actually MATLAB documentation: R = chol(A) produces upper triangular R with A = R'*R. Correct.

Need note if no semicolon? Fine.

Could also use backslash. Need ensure A,S s.p.d. maybe check? Exam asks implement. Provide code and reasoning.

Need answer file Markdown. We can include code block.

Need maybe discuss numerical performance, avoid inv.

Let's craft with rigorous reasoning:
- Since A SPD, Cholesky A=R_A^T R_A with R_A upper triangular positive diagonal.
- Since S SPD, S=R_S^T R_S similarly.
- From A, X = R_A^{-1} R_S solves: X^T A X = (R_A^{-1} R_S)^T (R_A^T R_A)(R_A^{-1}R_S) = R_S^T R_S=S.
- It is upper triangular: product of upper triangular matrices RA^{-1}, RS. Positive diagonal unique under convention from A.
- Implementation: RA=chol(A); RS=chol(S); X=RA\RS; The backslash solves RA*X=RS. Since RA upper triangular, efficient forward/back substitution, no explicit inverse. Need verify RA\RS does RA^{-1}RS? In MATLAB A\B solves A*X=B, yes X=A^{-1}B. Good.
- Return.

Maybe include optional checks? The function as asked. Could include validation? Simpler:
function X = mateqsolve(A, S)
    RA = chol(A);
    RS = chol(S);
    X = RA \ RS;
end

Need mention if using chol with lower? no.

Need answer only B. User says reply exact content. Do that. 
Need no extra.