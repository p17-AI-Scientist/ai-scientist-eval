We need answer only content for B.md. Need parse. We need formulate scalar nonlinear equation in lambda after eliminating x. We also need implement Matlab function psi(A,b,x) returns value of Psi at a point x. There is slight notation collision: problem says psi: R->R in lambda; then implement psi(A,b,x) returns value of Psi at a point x. Likely x is scalar lambda? Need infer. They use function signature psi(A,b,x). It says "returns the value of Ψ at a point x" perhaps x is lambda variable. In MATLAB parameter named x but represents lambda. Need write function.

We need derive. System:
(A + λ I) x = b
||x||_2^2 - λ=0 => λ = ||x||^2. For lambda not in -eig(A), x = (A+λI)^{-1} b. Substitute into second: ||(A+λI)^{-1} b||^2 - λ =0. So ψ(λ)= ||(A+λI)^{-1}b||_2^2 - λ. Or alternative multiply? Since s.p.d. and λ? Need A+λI invertible for λ not negative eigenvalue. Zeros agree solutions. Could also use ψ(λ)= b^T (A+λI)^{-2} b - λ. Since spd, b^T >? This is scalar. If lambda unknown. Implementation function y=psi(A,b,x), x likely lambda. y = norm((A + x*eye(size(A,1))) \ b)^2 - x. Need handle large sparse: eye(size(A,1)) potentially sparse? Use speye. But if A is sparse, A + x*speye(size(A,1)). Could do y = norm((A + x*eye(size(A)))\b)^2 - x. In Matlab \b solves. For large sparse use speye. Need exact.

Potential ambiguity: If they ask "at a point x" maybe they want psi evaluated at vector x? Wait Question B says "Through elimination of x from (2) one arrives at scalar non-linear equation in unknown λ, whose solutions agree with zeros of function ψ:R→R. State this function ... and implement Matlab function function y = psi(A, b, x) which returns value of Ψ at a point x for given mat A and rhs b." They name argument x but it should be scalar lambda. In MATLAB maybe x is the scalar point. We can mention x here denotes λ. Could write:
function y = psi(A,b,x)
r = (A + x*speye(size(A,1))) \ b;
y = r' * r - x;
end
or norm(r)^2 - x. Norm(r)^2 equals dot.

Need rigorous reasoning. State assumptions: λ not eigenvalue of -A so A+λI invertible. For each λ satisfying second? Actually if A+λI singular, equation may or not solvable. At zeros of ψ, invertibility needed, since x elimination. If λ is eigenvalue of -A and b in range, could be solution not captured? But exam likely ignore or note.

Let's craft final answer B.md markdown. Since must only answer file. Need include function and reasoning. Need not mention A? It's B only. Use exact content. Ensure MATLAB function syntax correct. If x scalar. Use sparse identity to maintain sparsity.

Potential issue: In MATLAB, function y=psi(A,b,x) if A sparse, A + x*speye(size(A)) works. size(A) returns [n n] for 2-D; speye(size(A)) works? In MATLAB speye accepts m,n or [m,n]. Yes speye(size(A)) might work? I think speye(m,n) and speye([m n])? Matlab speye(S) where S is vector? Need be safe: n=size(A,1); I=speye(n); u=(A+x*I)\b; y=norm(u)^2 - x; end.

If A full, speye gives sparse but sum might become sparse? In MATLAB, full + sparse usually sparse? Actually A + x*speye(n) if A full, result may be sparse? MATLAB may produce sparse or full? To avoid issues, use eye(n) for compatibility, but large sparse matrix. Better:
n=size(A,1);
u=(A + x*speye(n))\b;
y=real(u'*u) - x;? For real, norm(u)^2.

Since A,b real, u real. y=norm(u)^2 - x.

Wait if x λ and A+λI may be singular. Function may inf/nan, acceptable.

Need state ψ(λ)=||(A+λI)^{-1}b||^2 - λ = b^T(A+λI)^{-2}b - λ. Since A symmetric, inverse symmetric. Actually (A+λI)^{-2}. For lambda not negative eig.

We can also derive from first equation: x=(A+λI)^{-1}b. Substitute into second: ||...||^2 - λ=0. Correct.

Double-check if Newton for system (2) has λ positive? In equation (2), λ = ||x||^2≥0, so lambda nonnegative if solution. But scalar function can be defined real except singular. Zeros should be nonnegative? If λ negative? Could be? Since second imposes λ=||x||²≥0. But zeros of ψ with negative lambda? If ψ zero, λ=norm(...)²≥0 automatically, so no negative zeros. Good.

Need mention if matrix inversion expression. Also s.p.d. ensures A+λI s.p.d. for λ≥0, invertible.

We respond with Markdown. Need maybe answer only content. Final.