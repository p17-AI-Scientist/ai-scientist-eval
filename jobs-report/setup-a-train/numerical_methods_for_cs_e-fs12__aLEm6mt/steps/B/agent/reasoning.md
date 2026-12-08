We need answer Question B. Need parse carefully. Problem statement mentions function ψ: R -> R, elimination of x from (2) scalar nonlinear equation in λ. They ask state function (can use inverses of matrices) and implement Matlab function

function y = psi(A, b, x)

which returns value of Ψ at a point x for given A and b.

Confusing: ψ should be in λ but Matlab signature psi(A,b,x) with x variable? Maybe they denote point x as λ? Need infer. Need write complete answer to /app/answers/B.md. We cannot actually write file but final should be content. Need know expected exam answer.

Let's derive. System (2):
(A + λ I) x = b
||x||_2^2 - λ = 0.

From first equation, for given λ (provided A+λI invertible), x(λ) = (A+λI)^{-1} b. Then second equation becomes λ = ||x(λ)||^2. Rearranged ψ(λ)=0. Candidate ψ(λ)= ||(A+λI)^{-1} b||_2^2 - λ. Or λ - norm squared depending. Need "whose solutions agree with zeros of ψ". Usually define ψ(λ) = ||(A+λI)^{-1}b||_2^2 - λ. Then zeros solve λ=||...||². They might use ψ(λ)= b^T(A+λI)^{-2} b - λ. Since norm squared. Then implement function y=psi(A,b,x) returns Ψ at point x. Here x could denote λ? But signature variable x. Maybe they use x as scalar point (lambda). The problem says "at a point x for a given matrix A and right hand side b". It might be from an exam where function psi(A,b,x) x scalar. Need produce MATLAB code. Could be:
function y=psi(A,b,x)
    y = norm((A + x*eye(size(A))) \ b)^2 - x;
end
or y = b'*((A+x*eye(size(A)))\ (??))? Need be careful: norm((A+xI)\b)^2. That uses inverse.

But maybe they expect ψ(x) = b^T (A+xI)^{-2} b - x, implemented as:
function y = psi(A,b,x)
    y = b' * ((A + x*eye(size(A))) \ b) - x? Wait norm squared of (A+λI)^{-1} b. Compute w=(A+λI)\b; y=w'*w - λ. Could also use b' * ((A+λI)\( (A+λI)\b))? No, if B=A+λI, x=B^{-1}b, ||x||² = b^T B^{-T}B^{-1} b. Since A s.p.d. and λ? If B symmetric, B^{-T}=B^{-1}, so = b^T B^{-2} b. But B may not SPD if λ negative. For general inverse, norm is correct.

Need consider "large sparse s.p.d. matrix" maybe use inverse only conceptually, not compute. But implementation can use matrix inverse? They explicitly "you can use inverses of matrices". For A sparse, using eye(size(A)) maybe okay. Could use A + x*speye(size(A)). But exam code likely simple.

Need answer B likely include derivation and MATLAB function. The final answer should be Markdown content. Need only final content. Let's craft rigorous reasoning.

Let's review entire context: Problem 3 zero finding. Question A Newton iteration. Question B elimination x from (2) arrives at scalar nonlinear equation in unknown λ, whose solutions agree with zeros of ψ: R->R. State this function (can use inverses) and implement Matlab function psi(A,b,x) which returns value of Ψ at point x for given A and b.

Potential nuance: The function ψ maybe defined as ψ(λ)= b^T(A+λI)^{-1} b - λ? Wait elimination of x? Let's derive alternative. From second equation λ = ||x||². Then first: (A+||x||² I)x=b. To eliminate x? Maybe multiply first by x^T? Since A + λ I, x = (A+λI)^{-1}b. Yes above.

Could there be scalar equation involving λ as ψ(λ)= ||(A+λ I)^{-1} b||² - λ. That's it.

But signature psi(A,b,x) uses x as λ? Maybe they might call the scalar unknown x in implementation. The problem statement says "at a point x" not λ. Could be a typo: returns value of ψ at point x (where x is scalar λ). In MATLAB we can use parameter lambda but signature fixed x. Use x scalar as λ.

Need implement robustly? Use `(A + x*eye(size(A)))\b`. For sparse large matrix, `speye`. If A is sparse, `eye` makes dense? Better use `speye(size(A,1))` or `A + x*speye(size(A))`. Since A might be large sparse, using speye preserves sparsity. But in exam, simpler eye okay. But rigorous answer could mention for sparse A use speye. The required function signature exactly `function y = psi(A, b, x)`. We can implement using `speye` to be efficient. But if A is dense, speye plus dense yields dense anyway. It is fine. Code:
function y = psi(A, b, x)
    I = speye(size(A,1));
    u = (A + x*I) \ b;
    y = (u' * u) - x;
end
Alternatively `norm(u)^2 - x`.

Need ensure if x is vector? No scalar λ. Use `size(A,1)`.

Need mention assumptions: A+xI nonsingular; if singular define as not defined or return Inf/NaN. Not necessary.

Need maybe state equivalent ψ(λ)=b^T(A+λI)^{-2}b - λ if A symmetric and inverse symmetric. But norm squared expression is safer.

Need "whose solutions agree with zeros of ψ". Actually if ψ(λ)=||(A+λI)^{-1}b||² - λ, a zero λ* gives x(λ*) satisfying first eq and λ*=||x||². Conversely a solution (x,λ) gives x=(A+λI)^{-1}b if invertible and λ=||x||², so ψ(λ)=0. Good.

Need output final as Markdown. Could include derivation and code block. The problem asks "Write complete answer to /app/answers/B.md in Markdown". We need final only content. We should not mention inability. Provide exact file content.

Let's consider if there is hidden trick: The scalar equation could be ψ(λ)=‖(A+λI)^{-1}b‖₂²−λ. However if A+λI singular, x elimination invalid. But zero finding domain excludes singular λ maybe.

Maybe they expect ψ(λ) = b^T (A+λI)^{-1} b - λ? Wait let's test: Starting from (A+λI)x=b. Taking norm squared of both sides? ‖(A+λI)x‖²=‖b‖². Substitute λ=||x||². Not simple. Multiply first by x^T? x^T(A+λI)x = x^T b. Since A SPD, x^T A x + λ ||x||² = x^T b. And λ=||x||², so x^T A x + λ² = x^T b. But x=(A+λI)^{-1}b. Then x^T b = b^T(A+λI)^{-1}b (since B symmetric). Then λ=||x||² = b^T B^{-2}b. No.

Wait, there is another elimination: From first equation, (A+λI)x=b. For given x? Hmm "elimination of x from (2)" could mean using the second equation to write λ=||x||², substitute into first: (A+||x||² I)x=b, still x vector. Not scalar. To get scalar in λ, solve first for x as above and substitute into second. That's standard.

Could ψ be defined as ψ(λ)=x(λ)^T x(λ)-λ. Implementation function signature psi(A,b,x) where x is λ. Yes.

Need maybe include inverse formula: ψ(λ)=b^T (A+λI)^{-T}(A+λI)^{-1}b - λ. If A symmetric, =b^T(A+λI)^{-2}b - λ. Actually A SPD, A+λI symmetric for any real λ, so (A+λI)^{-T}=(A+λI)^{-1}. So ψ(λ)=b^T(A+λI)^{-2}b - λ. But if λ negative and A+λI indefinite but still symmetric. If A+λI nonsingular, symmetric inverse. So yes.

Implementation using norm of u is correct. Could compute y = norm((A + x*eye(size(A)))\b)^2 - x; That is concise.

Potential issue: The function's argument x in signature might be the vector x? The problem says "which returns the value of Ψ at a point x" but if ψ: R→R, point x is scalar. They might have reused x as scalar. Could there be question asks implement psi(A,b,x) returning Ψ at a point x for given A and b, where x is λ? Yes.

Let's craft final Markdown with explanation.

Need include rigorous reasoning "for each claim". We can state:

For λ such that A+λI invertible, unique x=x(λ)=(A+λI)^{-1}b solves first equation. Imposing second yields
||x(λ)||²=λ. Define
ψ(λ)=||(A+λI)^{-1}b||₂²−λ.
Then λ is zero iff corresponding x satisfies system. If (x,λ) solves (2), then first equation gives x=(A+λI)^{-1}b and second gives ψ(λ)=0. Conversely, if ψ(λ)=0, set x=(A+λI)^{-1}b; then first holds and ||x||²−λ=ψ(λ)=0, so second holds. Equivalent ψ(λ)=b^T(A+λI)^{-2}b−λ because A+λI symmetric.

Matlab function:
```matlab
function y = psi(A, b, x)
% PSI evaluates psi(x) = ||(A + x*I)^{-1} b||_2^2 - x.
% Here x is the scalar lambda from the derivation.
    n = size(A, 1);
    u = (A + x*speye(n)) \ b;
    y = (u' * u) - x;
end
```
Need if A maybe dense and `speye` available. It is standard. Could use `eye(n)` to avoid if not sparse? Both. `speye` returns sparse; A may be sparse. If A is dense, A + x*speye gives sparse? Actually adding full A + sparse gives full? In MATLAB, full + sparse returns full? I think yes. But safe. Could use `I = eye(n);` for simplicity. Since problem context large sparse, `speye` better. Maybe exam expects `eye`. Use `speye` and mention use `eye` if dense. But exact function should compile. `speye` is standard.

Let's think: If A is a matrix, `speye(size(A))` with size vector returns sparse identity size(A). Better `speye(size(A,1))`. Use:
function y = psi(A, b, x)
    n = size(A,1);
    u = (A + x*speye(n)) \ b;
    y = u'*u - x;
end
This works. For complex? A real. `u'*u` gives norm squared. For real vector, `u'*u` is sum squares. Good. If b column.

Could also use `norm(u)^2 - x`. More readable.

Need maybe note if `A+xI` singular, MATLAB returns warning/error; function defined only where invertible.

We need final answer only content of B.md. It should be in Markdown. Use LaTeX. No extra.

Let's produce final.