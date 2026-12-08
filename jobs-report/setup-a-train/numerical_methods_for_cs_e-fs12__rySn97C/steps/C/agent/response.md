

# Question C Solution

## 1. Theoretical Basis for Order Estimation
The global error of a numerical time-stepping method with uniform step size $h = T/N$ typically exhibits asymptotic behavior of the form
$$
\|\mathbf{y}(T) - \mathbf{y}^{(N)}\|_2 \approx C h^p = C \left(\frac{T}{N}\right)^p,
$$
where $C$ is a constant independent of $N$, and $p$ is the order of convergence. Taking the logarithm of the error ratio between two consecutive refinements $N_k$ and $N_{k+1}$ allows us to isolate $p$:
$$
p_k = \frac{\log \|\mathbf{y}(T) - \mathbf{y}^{(N_k)}\|_2 - \log \|\mathbf{y}(T) - \mathbf{y}^{(N_{k+1})}\|_2}{\log N_{k+1} - \log N_k}.
$$
Since the sequence is defined as $N_k = 2^{k+3}$, we have $N_{k+1}/N_k = 2$, simplifying the estimator to:
$$
p_k = \log_2\left( \frac{\|\mathbf{y}(T) - \mathbf{y}^{(N_k)}\|_2}{\|\mathbf{y}(T) - \mathbf{y}^{(N_{k+1})}\|_2} \right).
$$
By computing $p_k$ for $k=1,\dots,5$ and taking the average, we obtain a robust estimate of the asymptotic order, mitigating pre-asymptotic effects.

## 2. MATLAB Implementation
The function `lforder` first computes a high-accuracy reference solution $\mathbf{y}_{\text{ref}} \approx \mathbf{y}(T)$ using `lfode45` (which suppresses integration error via tight tolerances). It then loops over the prescribed time steps $N \in \{2^4, \dots, 2^9\}$, evaluates the leapfrog approximation using `lf`, and computes the $L^2$-errors. Finally, it estimates and returns the average convergence order.

```matlab
function order = lforder(f, y0, T)
    % Compute high-accuracy reference solution
    y_ref = lfode45(f, y0, T);
    
    % Define sequence of time steps
    Ns = 2.^(4:9);
    num_steps = length(Ns);
    errors = zeros(num_steps, 1);
    
    % Compute errors against the reference solution
    for k = 1:num_steps
        N = Ns(k);
        y_N = lf(f, y0, T, N);
        errors(k) = norm(y_ref - y_N, 2); % 2-norm as specified
    end
    
    % Estimate empirical order of convergence
    % p_k = log_2(E_k / E_{k+1})
    orders = log2(errors(1:end-1) ./ errors(2:end));
    
    % Return average order as the final estimate
    order = mean(orders);
    
    fprintf('Computed orders for consecutive refinements:\n');
    fprintf('p = %s\n', mat2str(orders));
    fprintf('Average order of convergence: %.4f\n', order);
end
```

## 3. Application to the Given Test Case
For the specified parameters $d=1$, $\mathbf{f}(y) = \sin(y)$, $\mathbf{y}(0)=1$, and $T=1$, the function operates on scalar values (treated as $1\times 1$ vectors by MATLAB). 

The leapfrog scheme is a second-order accurate method ($p=2$). Consequently, halving the timestep $h$ should reduce the error by a factor of approximately $2^2 = 4$. The computed ratios $E_k / E_{k+1}$ will converge to 4 as $N$ increases, yielding empirical orders $p_k \approx 2.0000$. The average of these values will be reported as the output `order`. 

Because `lfode45` is configured with absolute and relative tolerances of $10^{-10}$ and $10^{-8}$, its discretization error is several orders of magnitude smaller than the leapfrog error for $N \geq 16$. Thus, the observed errors are dominated by the leapfrog truncation error, and the computed order accurately reflects the theoretical convergence rate of the scheme.