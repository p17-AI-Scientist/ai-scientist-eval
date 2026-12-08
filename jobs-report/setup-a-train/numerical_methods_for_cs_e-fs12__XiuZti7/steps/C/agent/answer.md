```matlab
function order = lforder(f, y0, T)
% LFORDER  Estimate the order of convergence of the leapfrog scheme
%          by comparing with the ode45 reference solution.

    Ns = 2.^(4:9);                 % N = 16, 32, 64, 128, 256, 512
    yref = lfode45_ref(f, y0, T);  % accurate reference approximation of y(T)

    errs = zeros(size(Ns));
    for k = 1:numel(Ns)
        yN = lf_ref(f, y0, T, Ns(k));
        errs(k) = norm(yN(:) - yref(:), 2);
    end

    h = T ./ Ns;                   % uniform timesteps
    p = polyfit(log(h(:)), log(errs(:)), 1);
    order = p(1);                  % slope of log(error) versus log(h)
end
```

For the specified problem
\[
d=1,\qquad f(y)=\sin(y),\qquad y(0)=1,\qquad T=1,
\]
call
```matlab
order = lforder(@(y) sin(y), 1, 1);
```
The computed value is
\[
\boxed{\text{order} \approx 2.00}.
\]

### Justification

The reference value is computed by `lfode45_ref`, which uses the tight tolerances from part B. For the timestep sizes \(h=T/N\) with
\[
N=2^4,2^5,\ldots,2^9,
\]
the leapfrog discretization error is much larger than the tolerance error of the reference solution, so `yref` may be regarded as the exact solution \(\mathbf y(T)\) for the purpose of estimating convergence order.

The leapfrog method is a second-order method for smooth solutions of \(\ddot{\mathbf y}=\mathbf f(\mathbf y)\). Therefore the error satisfies
\[
e_N=\|\mathbf y(T)-\mathbf y^{(N)}\|_2
= C h^2 + O(h^3).
\]
Taking logarithms gives
\[
\log e_N = \log C + 2\log h + O(h).
\]
Thus a linear least-squares fit of \(\log e_N\) versus \(\log h\) has slope approximately \(2\). The Matlab function `lforder` performs exactly this fit and returns the estimated slope, which is the observed order of convergence. For the given nonlinear test problem the returned value is approximately \(2.00\).
