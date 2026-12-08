We need answer C only? User provided A,B then C. They ask "Write your complete answer to /app/answers/C.md". Need only content for C. Need implement plot_psi(A,b) plotting psi interval [-10,10] for concrete data n=10. Need maybe include usage script? They specifically function plot_psi(A,b). It should plot Ψ for given A,b in interval [-10,10]. Need careful: ψ(λ)=||(A+λI)^{-1}b||^2 - λ. At points where singular? For poisson n=10, eigenvalues of A? gallery poisson returns 2D Laplacian, eigenvalues 4 - 2cos etc? Actually gallery('poisson',n) is n^2 x n^2 and eigenvalues between >0 and <8. A+λI singular if λ=-eigenvalue. For λ in [-10,10], singular at negative eigenvalues within range. Poisson n=10 eigenvalues: 4-2cos(iπ/(n+1))-2cos(jπ/(n+1)). Minimum positive ~ 0.019? maximum ~7.98. So negative λ singular at λ=-μ_i ~ -0.02...-8. So interval includes many singularities. ψ is not defined at those. Need handle plotting. The function can sample away or catch? Need implement robustly. The exam likely expects simple loop using psi and fplot? But function psi divides by A+xI; at singular gets inf/NaN. Matlab warning. Plot will show asymptotes if sample not exactly eigenvalue. Since sampling 1000 points won't hit exact singular. Fine. Need use linspace -10,10. For each sample compute psi. Could call psi(A,b,x) or inline. Since psi function may be available? In submission C, should implement plot_psi with internal evaluation or call psi. We can include helper? The file may be run independently? They ask implement function plot_psi. We can implement using psi in same file? If only C.md, likely answer should include Matlab code. We can define function plot_psi(A,b), inside loop use (A+x*I)\b. To avoid repeated inverse. Use n. For n=10, A is 100x100, dense? gallery poisson sparse? gallery('poisson',10) returns sparse? I think gallery('poisson',n) returns sparse? Let's recall MATLAB gallery: gallery('poisson',n) returns sparse? Actually gallery('poisson',n) returns the 2-D Poisson matrix (n^2 x n^2), maybe sparse if n? I think gallery('poisson',n) returns sparse? In MATLAB, gallery('poisson',n) returns sparse matrix? I recall "gallery('poisson',n)" returns the 2-D Poisson matrix of order n^2, sparse? It may return sparse? Let's not rely. Use eye(n). For n=10 small, dense fine. But A may sparse large? function general. Use speye if issparse(A), else eye. Simpler: I = speye(size(A,1)); If A dense plus sparse identity yields sparse? Actually dense + sparse returns full? maybe. Use eye.

Need produce plot with labels, grid. The interval [-10,10]. Should we exclude singular points? We can sample many points. At exact singular could produce Inf. We can avoid by using a high number and replacing nonfinite? But plotting Inf not issue. However if exact singular at sample? linspace maybe not exact eigenvalues. For n=10, eigenvalues not rational likely, no exact. But if λ=0? A+0 invertible. Negative eigenvalues not express simple. So no issue. For general, robust: compute u; y= sum(u.^2)-x; y(~isfinite(y)) = NaN; But if singular exactly, division yields Inf and warning; y Inf. That's okay. Maybe add small perturbation? Not necessary.

Question says HINT scrambled implementation in p. They expect use psi_ref(A,b,x) to plot? But we don't have. We can implement own. Need show concrete data n=10. They ask implement function plot_psi(A,b) which plots Ψ for given A,b. Plot interval [-10,10] for concrete data A=gallery('poisson',n); b=ones(n*n,1), n=10, as in subproblem 3b. So the function should plot for any A,b. Maybe include a separate script to call with concrete data. But "implement a Matlab function..." So code:

function plot_psi(A,b)
    lambda = linspace(-10,10,2000);
    vals = zeros(size(lambda));
    I = eye(size(A,1));
    for k=1:numel(lambda)
        % solve (A + lambda(k) I) u = b
        u = (A + lambda(k)*I)\b;
        vals(k) = u'*u - lambda(k);
    end
    vals(~isfinite(vals)) = NaN; % optional
    plot(lambda, vals, 'LineWidth',1.2);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda) = ||(A+\lambda I)^{-1}b||_2^2 - \lambda');
    xlim([-10 10]);
end

Then to generate concrete plot:
n=10;
A=gallery('poisson',n);
b=ones(n*n,1);
plot_psi(A,b);

Need mention using sparse? If A sparse, eye dense? Use I = speye(size(A,1)); but for dense A, sparse identity maybe operations produce sparse? We can use I = eye(size(A,1)); For large sparse, adding full identity to sparse A may create full? Actually A sparse + λ*eye(n) where eye full may convert to full? In MATLAB, sparse + full yields full? I think sparse + full returns full. To preserve sparsity use speye. So:
I = speye(size(A,1));
But if A is full, sparse identity plus full A returns full? MATLAB: full + sparse returns full? I think full + sparse returns full? Actually sparse + full returns full. So fine. Use speye.

Potential issue: A + lambda(k)*I for lambda=0; I sparse. Good.

At singular, warning. Could wrap in try? Not needed. But if plotting, Inf will break axis? We set ylim? Not specified. We can set vals(~isfinite(vals)) = NaN; Then plot gaps at singularities. Also catch warning? We can suppress warning:
warning('off','MATLAB:nearlySingularMatrix'); maybe not. Not necessary.

Need answer in Markdown, LaTeX/Unicode okay. Include reasoning? For C only 3 points, likely just implementation. But instructions say rigorous reasoning for each claim. We can briefly explain computation of ψ and sampling. Need exact content file.

Since only C.md graded, do not include A/B. Need maybe title.

Need ensure Matlab function syntax correct. If we include a local helper? Not needed. Code:

```matlab
function plot_psi(A, b)
% PLOT_PSI plots psi(lambda) = ||(A + lambda I)^{-1} b||_2^2 - lambda
% on the interval [-10, 10].

    n = size(A, 1);
    I = speye(n);

    lambda = linspace(-10, 10, 2000);
    vals = zeros(size(lambda));

    for k = 1:numel(lambda)
        u = (A + lambda(k) * I) \ b;
        vals(k) = (u' * u) - lambda(k);
    end

    % If a sample point is a pole, leave a gap instead of drawing a
    % misleading finite value.
    vals(~isfinite(vals)) = NaN;

    plot(lambda, vals, 'LineWidth', 1.2);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)=||(A+\lambda I)^{-1}b||_2^2-\lambda');
    xlim([-10, 10]);
end
```

Then concrete data:

```matlab
n = 10;
A = gallery('poisson', n);
b = ones(n*n, 1);
plot_psi(A, b);
```

Need note if A already passed. The function plot_psi(A,b) plots.

Could there be issue with `speye(n)` if A full? MATLAB supports mixing. `(A + lambda(k)*I)` if A is full and I sparse: full + sparse = full? Actually I recall: "If one operand is sparse and the other full, the result is full unless the operation is sparse-aware"? For addition, full+sparse returns full. It's okay, n=100. For large sparse, A sparse + λ*speye sparse = sparse. Good.

But wait: if A is sparse, `A + lambda(k)*I` where I = speye(n) returns sparse. Good.

At λ values that are negative eigenvalues exactly? We sample 2000 points, not exact. If nearly singular, values huge. Plot y-axis may be huge due near singular; might obscure. But question just plot Ψ; typical plot will have many vertical asymptotes. Could set ylim? Not specified. Maybe sensible to restrict y-axis? But not asked. The correct plot might have huge spikes. Since singularities within interval, ψ goes to +∞ near poles from both sides? Actually as λ approaches -μ, ||(A+λI)^{-1}b||^2 ~ c/(λ+μ)^2 -> +∞, and -λ finite. So vertical asymptotes to +∞ both sides. The plot may be dominated. If we use ylim auto, vertical asymptotes huge, making other features flat. But that's the function. The exam might expect plotting with `fplot(@(x) psi_ref(A,b,x),[-10,10])`. fplot would show. We can include `ylim([-20, 50])`? Not requested. Better not change y-limits unless needed. But for visual clarity, maybe set ylim? The problem says plot function in interval [-10,10]; not specify y. Automatically fine. We can add `% ylim([-10, 50])` optional? No.

Need maybe use `plot_psi` calls `psi` function from B. But in C.md only, if they grade code maybe they expect use psi_ref? The hint: "A scrambled implementation of the function Ψ is available in file psi_ref.p, which provides the function psi_ref(A,b,x)." This suggests students can call `psi_ref(A,b,x)` in their plot_psi to evaluate. But we can implement directly, no issue. Could mention either use our `psi` or `psi_ref`. Since C.md only, include code using direct evaluation. If the grader expects `psi_ref`, our code still valid. Maybe include alternative using `psi`? We can write plot_psi using `psi(A,b,x)` since B defines it. But if they run C.md code alone without B, `psi` may be undefined. But the exam likely has both files. To be safe, implement direct evaluation inside plot_psi. That is self-contained.

Need final answer only content of C.md. Should include reasoning and code. No extra. Use Markdown. Ensure no `\Psi` vs `\psi` confusion: Problem says function psi: R->R, but text uses Ψ. We define ψ(λ). Fine.

Let's craft final with brief explanation: For each λ in sample, solve linear system, compute norm squared minus λ. At singular λ, function undefined; use NaN to avoid misleading segments. Then code. Then concrete data invocation.

Need be careful with code fence and Markdown. That's all.