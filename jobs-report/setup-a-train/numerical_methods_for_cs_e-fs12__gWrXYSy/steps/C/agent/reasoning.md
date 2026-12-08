We need answer C only. Need provide complete answer to /app/answers/C.md. We need implement plot_psi. Need reason. Need likely use psi function from B; but in exam answer include code. Need plot Psi on interval [-10,10] for concrete data n=10 using gallery('poisson', n). Note gallery('poisson', n) yields n^2 by n^2 matrix. b=ones(n*n,1). Need plot. Need handle singularities? A = gallery('poisson',10) is SPD? It is 5-point Laplacian scaled? Likely SPD positive? Eigenvalues positive. For lambda in [-10,10], A+lambda I may become singular if lambda equals negative eigenvalue. Need be careful. But plot can evaluate and inf. The hint mentions psi_ref. But as answer, code can call psi(A,b,lambda) or inline.

Need answer only content markdown. Need include function. The prompt says only this file graded. We need produce answer file. For C, maybe code:

function plot_psi(A,b)
    lambdas = linspace(-10,10,1001);
    vals = zeros(size(lambdas));
    I = speye(size(A));
    for k=1:numel(lambdas)
        lam=lambdas(k);
        if abs(det?) no.
        x = (A+lam*I)\b;
        vals(k) = norm(x)^2 - lam;
    end
    plot(lambdas, vals);
    xlabel('\lambda'); ylabel('\psi(\lambda)'); title('\psi(\lambda)=||(A+\lambda I)^{-1}b||^2-\lambda');
    grid on;
end

But if singular, warning. For A poisson n=10, smallest eigenvalue? For 5-point Laplacian matrix gallery('poisson', n): It may be the standard 2D Laplace with eigenvalues 4 sin^2(pi i/(2(n+1))) + 4 sin^2(...) maybe. For n=10 min eigenvalue ~4 sin^2(pi/22)*2? Actually gallery('poisson', n) returns "Poisson" matrix: negative Laplacian? Need know. MATLAB gallery('poisson',n) is n^2 x n^2 sparse matrix. I recall gallery('poisson',n) returns the 2D Poisson matrix, from discretization of Poisson equation on n-by-n grid; it is symmetric positive definite? It may be block tridiagonal with 4 on diagonal, -1 off. Eigenvalues 4 - 2 cos(i*pi/(n+1)) - 2 cos(j*pi/(n+1)) = 2(2 - cos - cos) = 4 sin^2(...)+4 sin^2(...). Min ~? for n=10, min = 4 sin^2(pi/22)*2? Compute sin(pi/22)=0.1423, square .0203*4=.0810, times 2=.162. So eigenvalues positive ~0.162 to 7.84. For lambda in [-10,10], A+lambda I singular at lambda = -mu where mu eigenvalues. Negative eigenvalues of A => singular negative near -0.162 etc. So plot has poles. Need maybe use array with small epsilon. But for plotting maybe acceptable. Need answer.

Need also mention use of psi_ref? Since hint says psi_ref available. But in answer, code can call psi_ref(A,b,lam) to evaluate. But if no psi_ref, include local psi? The question asks implement plot_psi. Could define using anonymous? We can use built-in function from B? They want plot. We should include robust code. Since answer file only, include code. Could include error handling around singular. But not necessary.

Need rigorous reasoning: For each lambda in [-10,10], evaluate Psi(lambda)=||(A+lambda I)^-1 b||^2 - lambda. Generate sample points and plot. For n=10, A=gallery('poisson',10); b=ones(100,1). If use exact eigenvalues? Not needed.

Need maybe include example call:

n=10; A=gallery('poisson',n); b=ones(n*n,1); plot_psi(A,b);

Implementation:

function plot_psi(A, b)
    lambda = linspace(-10, 10, 2001);
    y = zeros(size(lambda));
    I = speye(size(A));
    for k = 1:numel(lambda)
        M = A + lambda(k)*I;
        % avoid exact singular points
        warning('off','MATLAB:nearlySingularMatrix');
        x = M \ b;
        warning('on','MATLAB:nearlySingularMatrix');
        y(k) = norm(x)^2 - lambda(k);
    end
    figure;
    plot(lambda, y, 'LineWidth', 1.2);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('\psi(\lambda) = ||(A+\lambda I)^{-1}b||_2^2 - \lambda');
end

But if singular exactly, M\b returns huge or inf, plot spikes. linspace may not hit exact eigenvalues. Good.

Need maybe use psi_ref? The hint: "A scrambled implementation... psi_ref(A,b,x)" Could show using it:
vals(k) = psi_ref(A,b,lambda(k));
But as a written answer, maybe define own. However they might expect using psi_ref? Since it's a hint, maybe okay either.

Need ensure MATLAB function signature exactly plot_psi(A,b). Use n = sqrt(size(A,1)); but not needed. Data concrete. Need perhaps include n=10 demonstration.

Potential issue: interval [-10,10] and matrix A+lambda I may be singular; the plotted function has vertical asymptotes. A simple plot works. Could restrict? No.

Need answer in Markdown with reasoning and code. Since user asks "Write your complete answer to /app/answers/C.md in Markdown... Only this file graded." As ChatGPT final should be exact content of answer file. So we output Markdown. Need not mention "Question C". Let's craft.

Need "rigorous reasoning for each claim". Explain function psi from B: For given lambda, x solves (A+lambda I)x=b if invertible. Then psi(lambda)=||x||^2 - lambda. To plot, sample interval. Use system solve for each. For concrete data, n=10, size A is 100x100, b length 100. A=gallery('poisson',10). Since A is sparse, use speye. The plot command.

Need include code block. Maybe include call example.

Let's produce final.