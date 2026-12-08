The user wants me to answer Question C of a Numerical Methods exam.
The task is to implement a MATLAB function `plot_psi(A, b)` that plots the function $\psi$ (which is denoted as $\Psi$ in the problem statement, but previously derived as $\psi(\lambda)$) for a given matrix $\mathbf{A}$ and vector $\mathbf{b}$.
The interval is $[-10, 10]$.
The specific data is $A = \text{gallery}('poisson', n)$, $b = \text{ones}(n^2, 1)$, with $n=10$.
The hint mentions a `psi_ref(A, b, x)` function, but the problem statement asks to implement `plot_psi(A, b)`. It's likely I should use my implementation from Question B or the hint function, but since I can't actually run code, I should just provide the code that *would* work. The prompt asks for the content of the answer file `/app/answers/C.md`.

I need to write MATLAB code.
The function signature is `function plot_psi(A, b)`.
Inside the function, I need to:
1. Define the grid for $\lambda$ (or `x` as per the variable name in the hint) over $[-10, 10]$.
2. Evaluate $\psi(\lambda)$ for each point on the grid.
3. Plot the result.

The problem statement says "Plot the function in interval $[-10, 10]$ for the concrete data... with $n=10$, as in sub-problem (3b)."
Wait, the function `plot_psi(A, b)` takes `A` and `b` as arguments. It shouldn't hardcode $n=10$ inside the function if it's a general function, but the question asks to "Plot the function in interval ... for the concrete data ... with n=10".
Usually, in these exams, if the function signature is `function plot_psi(A, b)`, I should probably assume the user calls it with the specific matrices, OR I should include the setup code within the function or as a script.
However, the prompt says "Implement a Matlab function `function plot_psi(A, b)`".
If I implement it strictly as a function, I can't easily generate the plot for the *specific* data inside the function unless I recompute A and b or assume the caller provides them.
Let's re-read carefully: "Implement a Matlab function ... which plots $\Psi$ for a given matrix $\mathbf{A}$ and right hand side vector $\mathbf{b}$. Plot the function ... for the concrete data ... with n=10".
This phrasing is slightly ambiguous. Does it mean:
a) Write a function `plot_psi(A, b)` that works for any A, b, and then show how to call it with the specific data?
b) Write a function that plots it for the specific data? But the signature has arguments.

Let's look at the structure. "Implement a Matlab function ... for a given matrix ... Plot the function ... for the concrete data".
Usually, this implies writing the function, and perhaps the exam expects the code to handle the specific case if $n$ is known, OR just write the general function. Given the signature `plot_psi(A, b)`, it must be a function of A and b.
The "Plot the function ... for the concrete data" part likely instructs *me* (the student) on what the plot looks like or implies that the function should be able to handle this data. Since `n` is not an argument, I cannot reconstruct $A$ inside the function unless I hardcode the logic for `gallery('poisson', 10)`.
However, often in these contexts, the function might just plot whatever A and b are passed in.
Let's assume the standard interpretation: Write the function `plot_psi(A, b)` that plots $\psi$ for the provided A and b. The text about "concrete data" might be context for the student to verify their answer, or it implies the function should be tested with that data.
Actually, looking at the hint: `psi_ref(A, b, x)` exists.
I will implement `plot_psi` using the definition derived in B.
I should probably use `linspace` for the grid.
I should probably call `plot`.

Let's refine the plan.
1. Define a dense grid of $\lambda$ values in $[-10, 10]$.
2. Compute $\psi(\lambda)$ for each value.
   $\psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda$.
   Efficiently: solve $(\mathbf{A} + \lambda \mathbf{I}) \mathbf{w} = \mathbf{b}$, then compute $\|\mathbf{w}\|^2 - \lambda$.
3. Plot `lambda` vs `psi`.
4. Label axes.

Regarding the "concrete data" part:
If I write `function plot_psi(A, b)`, and the user calls it with the specific A and b, it will plot that.
If the question implies the function itself should generate the plot for the specific data, the signature `plot_psi(A, b)` contradicts that unless A and b are global or something, which is bad practice.
Most likely, the question asks for the function code, and the "Plot the function... for concrete data" is an instruction to the student to *ensure* the code works for that case or to describe what happens. But since I just need to provide the code, I will provide the function.

Wait, is it possible the question wants a script? "Implement a Matlab function ... function plot_psi(A, b)". No, it's a function.
I will provide the function code.

One detail: "Plot the function in interval [-10, 10] for the concrete data... with n=10, as in sub-problem (3b)."
This might mean I should include the definition of A and b inside the function if it's a self-contained example, but the signature `plot_psi(A, b)` suggests A and b are inputs.
Perhaps the question is asking to *show* the code for the function, and maybe the text about concrete data is just telling me what parameters to use if I were to run it, or it's a hint that for this specific problem n=10 (so A is 100x100).
I will stick to the signature.

The derivation from B:
$\psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda$.
Let $w = (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}$.
Then $\psi(\lambda) = w^T w - \lambda$.

Code structure:
```matlab
function plot_psi(A, b)
    % Define the interval
    lam = linspace(-10, 10, 1000);
    psi_vals = zeros(size(lam));
    
    for i = 1:length(lam)
        lambda = lam(i);
        % Solve (A + lambda*I) * w = b
        % Use backslash operator. Since A is sparse, use speye if not already done, 
        % but A is usually passed as sparse in this context.
        % Just to be safe with I, usually speye(n) is good.
        n = size(A, 1);
        w = (A + lambda * speye(n)) \ b;
        psi_vals(i) = w' * w - lambda;
    end
    
    plot(lam, psi_vals);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)');
end
```

Is there anything else?
The hint mentions `psi_ref`. I don't need to use it if I have the formula. The hint is likely for students who couldn't derive the formula. I will use the formula derived in B.

One small thing: "Plot the function ... for the concrete data ... with n=10".
If I strictly follow "Implement a Matlab function ... which plots ... for a given matrix A and ... b", then the function is general.
If the instruction meant "Write a script that plots the function for the concrete data", the signature would be different.
The phrasing "Plot the function in interval [-10, 10] for the concrete data... as in sub-problem (3b)" is slightly confusing when attached to a function with arguments.
Maybe the function should check if A and b match the specific data? No, that's unlikely.
Maybe the function should just plot it, and the "concrete data" part is just context for the exam question (i.e. "Make sure your plot looks like X").
I will provide the general function.

Let's double check the interval. $[-10, 10]$.
The matrix $A$ is s.p.d.
If $\lambda = -10$, and eigenvalues of A are around $\pi^2 n^2 / (n+1)^2 \approx 10$ for n=10?
Poisson matrix eigenvalues are $4 \sin^2(\frac{k \pi}{2(n+1)})$.
Max eigenvalue is roughly 4.
Wait, `gallery('poisson', n)` generates a matrix where the diagonal is 4.
Eigenvalues are $4 - 2\cos(\dots)$. Range $[0, 4]$.
Actually for `gallery('poisson', n)`, the matrix is $A$.
Eigenvalues are $\lambda_k = 4 \sin^2(\frac{k \pi}{2(n+1)})$.
Max eigenvalue is near 4.
So if $\lambda = -10$, $A + \lambda I$ has eigenvalues $4-10 = -6$. It is invertible.
So the interval $[-10, 10]$ is safe for invertibility.

I will write the solution in Markdown.

Structure of the answer:
1.  Code for `plot_psi`.
2.  Brief explanation.

The prompt asks for "rigorous reasoning for each claim".
Claim: The implementation correctly plots $\psi$.
Reasoning: Based on the derivation $\psi(\lambda) = \|(\mathbf{A} + \lambda \mathbf{I})^{-1}\mathbf{b}\|_2^2 - \lambda$. The code implements this vector-matrix-vector product efficiently by solving the linear system.

Let's refine the code.
Using `linspace` is standard.
Using a loop is fine for n=100 (10x10 poisson). It's small.
If A were large, we might need `fsolve` or something, but here we just need to plot a function, so a loop is appropriate.

Final check on the question text: "Plot the function in interval [-10, 10] for the concrete data ... with n=10".
This might imply I should just write the code that generates the plot for that specific case.
But the signature `function plot_psi(A, b)` is explicit.
I will assume the signature is the contract.

One detail: `speye` vs `eye`.
`A` is sparse. `A + lambda * eye(n)` will convert to full matrix if `eye(n)` is full.
It is crucial to use `speye(n)` to maintain sparsity and efficiency, although for n=100 it doesn't matter much. For "large sparse" matrices mentioned in the prompt, it is essential.
I will use `speye`.

Also, the prompt mentions "HINT: A scrambled implementation ... is available ... psi_ref".
This confirms I should just implement the logic.

I will formulate the response now.

One thought: The prompt says "Plot the function ... for the concrete data ... with n=10".
Maybe the function is supposed to define A and b itself?
"Implement a Matlab function ... function plot_psi(A, b) which plots ... for a given matrix A ...".
No, "for a given matrix A" implies A is an argument.
The "concrete data" part is likely just specifying the parameters for the student to verify their work or perhaps the exam question expects the student to call the function with those parameters in the exam script, but here I only provide the function definition.

Wait, is it possible the question asks for a script that calls the function?
"Implement a Matlab function [signature]".
No, it asks for the function.

I will provide the function code.

```matlab
function plot_psi(A, b)
    % plot_psi plots the function psi(lambda) = b'*(A + lambda*I)^(-2)*b - lambda
    % for the given matrix A and vector b.
    
    % Define the grid for lambda in the interval [-10, 10]
    lambda_vec = linspace(-10, 10, 1000);
    psi_vals = zeros(size(lambda_vec));
    
    % Precompute the size of A for the identity matrix
    n = size(A, 1);
    
    % Evaluate psi(lambda) for each lambda
    for i = 1:length(lambda_vec)
        lambda = lambda_vec(i);
        
        % Solve the linear system (A + lambda*I) * w = b
        % Using speye to keep the matrix sparse
        w = (A + lambda * speye(n)) \ b;
        
        % Compute psi(lambda) = ||w||^2 - lambda
        psi_vals(i) = w' * w - lambda;
    end
    
    % Plot the results
    figure;
    plot(lambda_vec, psi_vals, 'LineWidth', 1.5);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda) for the given problem');
    
    % Mark the interval limits
    xline(-10, '--');
    xline(10, '--');
end
```
This looks complete.

I should verify if I need to include the specific data generation code.
"Plot the function in interval [-10, 10] for the concrete data ... with n=10, as in sub-problem (3b)."
If I don't include the data generation, the user of the function has to provide it.
The question asks to "Implement a Matlab function ... which plots ... for a given matrix A and ... b".
This phrasing strongly supports the argument-based function.
The "concrete data" part is likely there to tell the student what to expect (e.g., number of roots, shape of curve).

I will provide the function code.

Double check the variable names.
Problem uses $\Psi$ and $\psi$. I used $\psi$.
The prompt asks for `psi_ref`.
The function name is `plot_psi`.

Is there any ambiguity about "n=10"?
`gallery('poisson', n)` creates a matrix of size $n^2 \times n^2$.
So for $n=10$, it's $100 \times 100$.
The code handles general $n$.

One nuance: $\mathbf{A}$ is s.p.d.
If $\lambda$ is very negative, say -10, and eigenvalues of A are close to 0 (Poisson matrix has eigenvalues close to 0 for small modes? No, Poisson matrix eigenvalues are bounded away from 0?
`gallery('poisson', n)` is positive definite.
Smallest eigenvalue is $\approx \pi^2/n^2$? No, for 1D Poisson it is. For 2D Poisson, it's similar.
For $n=10$, min eigenvalue is roughly $4 \sin^2(\pi/22) \approx 4 (\pi/22)^2 \approx 0.08$.
So at $\lambda = -10$, $A + \lambda I$ has eigenvalues $\approx -10 + 0.08 < 0$.
It is invertible.
So the code is safe.

Final check on the provided solution format.
"Write your complete answer to /app/answers/C.md".
I will write the Markdown content.

One thing: The prompt asks for "rigorous reasoning".
I should explain why the code implements $\psi$.
$\psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda$.
Let $\mathbf{w} = (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{b}$.
Then $\mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-1} \mathbf{w} = \mathbf{w}^T \mathbf{w} = \|\mathbf{w}\|_2^2$.
The code computes `w` by solving the linear system, then computes `w'*w - lambda`.

I will put the code in a code block and the explanation in text.

One potential issue: `xline` might not be available in very old Matlab versions, but `plot` with `ylim` or just `plot` is safer? `xline` is standard in newer versions (R2016a+). I'll use `xline` or just assume a modern environment. It's a standard university exam, likely modern Matlab.
Actually, just `plot` is fine. The interval is visual.

I'll stick to the plan.

Wait, looking at the hint `psi_ref(A, b, x)`.
Maybe I should use it?
"Implement a Matlab function ... which plots ... HINT: A scrambled implementation ... is available".
Usually, hints are for students who are stuck. I derived the formula, so I can implement it directly. Using a hint function would be weird if I'm asked to implement the plotting function myself.
However, if `psi_ref` is the "ground truth", maybe I should just call it?
No, "Implement a Matlab function ... which plots ...". It implies I write the logic.
If I just call `psi_ref`, I'm not really implementing the plotting logic, just calling the evaluation.
But plotting requires evaluating over a grid.
I will implement the evaluation loop as derived.

One final check on the interval.
The problem asks to plot in $[-10, 10]$.
My code does `linspace(-10, 10, ...)`. Correct.

The specific data $n=10$ is mentioned.
If I were to submit this to a grading script that runs the function with specific inputs, my function must accept A and b.
If the grading script runs a script that *calls* the function with the specific data, then the function doesn't need to know n=10.
This confirms my approach.

One edge case: `A` might be full or sparse. `speye` handles both (returns sparse identity, addition promotes to sparse if A is sparse, or full if A is full? No, `sparse + full` is full. `sparse + sparse` is sparse.
If `A` is full, `A + lambda * speye(n)` results in a full matrix. This is fine.
If `A` is sparse, it remains sparse. This is efficient.
The code is robust.

I will formulate the response.

Content of `/app/answers/C.md`:
1.  Heading.
2.  Brief theoretical justification (linking to B).
3.  MATLAB code.
4.  Brief description of the code.

I will ensure the MATLAB code is complete and correct.

```matlab
function plot_psi(A, b)
    % PLOT_PSI Plots the function psi(lambda) for the given matrix A and vector b.
    %
    % The function psi is defined as psi(lambda) = b' * (A + lambda*I)^(-2) * b - lambda.
    % The plot is generated over the interval [-10, 10].
    
    % Define a dense grid of lambda values
    lambda_grid = linspace(-10, 10, 1000);
    psi_values = zeros(size(lambda_grid));
    
    % Get the dimension of the system
    n = size(A, 1);
    
    % Evaluate psi(lambda) at each grid point
    for k = 1:length(lambda_grid)
        lambda = lambda_grid(k);
        
        % Solve (A + lambda*I) * w = b for w
        % We use the backslash operator which is efficient for sparse matrices.
        % speye(n) creates a sparse identity matrix to preserve sparsity if A is sparse.
        w = (A + lambda * speye(n)) \ b;
        
        % Compute psi(lambda) = ||w||_2^2 - lambda
        psi_values(k) = norm(w)^2 - lambda;
    end
    
    % Generate the plot
    figure;
    plot(lambda_grid, psi_values, 'b-', 'LineWidth', 2);
    grid on;
    xlabel('\lambda');
    ylabel('\psi(\lambda)');
    title('Plot of \psi(\lambda)');
    
    % Mark the interval boundaries
    xline(-10, 'r--');
    xline(10, 'r--');
end
```
I'll use `norm(w)^2` or `w'*w`. `w'*w` is slightly more fundamental for vectors, `norm` is fine too. `w'*w` is safer if `w` is complex (though here it's real). `w'*w` is standard.

I will write the final answer.
The prompt asks for "rigorous reasoning".
I will state:
"To plot the function $\psi(\lambda)$, we use the scalar formulation derived in Question B:
$$ \psi(\lambda) = \mathbf{b}^T (\mathbf{A} + \lambda \mathbf{I})^{-2} \mathbf{b} - \lambda. $$
This can be evaluated efficiently by solving the linear system $(\mathbf{A} + \lambda \mathbf{I})\mathbf{w} = \mathbf{b}$ for $\mathbf{w}$, yielding $\psi(\lambda) = \|\mathbf{w}\|_2^2 - \lambda$.
The MATLAB function below implements this evaluation over the interval $[-10, 10]$."

This covers the reasoning.

One detail: "HINT: A scrambled implementation ... is available ... psi_ref".
I will not use `psi_ref` in the code as I am providing the correct implementation. The hint is for reference.

The question asks for the file content. I will provide the markdown content.

One check: "Plot the function ... for the concrete data ... with n=10".
Does this mean I should add the code to generate A and b inside the function?
If I do that, the function signature `plot_psi(A, b)` is redundant.
If I don't, the function is general.
Given "Implement a Matlab function ... function plot_psi(A, b)", I will assume general.
The "concrete data" part is likely instructional for the student (e.g. "Make sure your plot matches the one you get for n=10").

Final plan:
1.  Markdown heading.
2.  Explanation of the formula used.
3.  The MATLAB code block.

I will write it out now.
