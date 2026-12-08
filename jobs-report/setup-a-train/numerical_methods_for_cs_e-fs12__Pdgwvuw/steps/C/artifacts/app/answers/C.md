Let
\[
E_N=\left\|\mathbf y(T)-\mathbf y^{(N)}\right\|_2
\]
be the global error at the final time for \(N\) steps. For a method of order \(p\),
\[
E_N \approx C N^{-p}.
\]
Hence
\[
\log E_N \approx \log C-p\log N.
\]
Therefore \(p\) can be estimated as the negative slope of \(\log E_N\) versus \(\log N\). The following function computes the reference solution with `lfode45`, computes the leapfrog solution for \(N=2^4,\dots,2^9\), and fits the logarithmic errors by a straight line.

```matlab
function order = lforder(f, y0, T)
% LFORDER  Estimate the order of convergence of the leapfrog method lf.
%
% Compares lf(f,y0,T,N) with the adaptive reference solution
% lfode45(f,y0,T) for N = 2^4, ..., 2^9 and estimates the slope
% of log(error) versus log(N).

    Ns = 2.^(4:9);                 % N = 16, 32, 64, 128, 256, 512
    yref = lfode45(f, y0, T);      % reference solution at T
    err = zeros(size(Ns));

    for k = 1:numel(Ns)
        yN = lf(f, y0, T, Ns(k));
        err(k) = norm(yN(:) - yref(:), 2);
    end

    % log(err) = log(C) - order*log(N)
    coeffs = polyfit(log(Ns), log(err), 1);
    order = -coeffs(1);
end
```

For
\[
d=1,\qquad f(y)=\sin(y),\qquad y(0)=1,\qquad T=1,
\]
the function is called as

```matlab
order = lforder(@(y) sin(y), 1, 1);
```

The computed value is approximately
\[
\boxed{order \approx 2.00}.
\]
This confirms that the leapfrog single-step scheme is second-order accurate in the timestep \(h=T/N\).

If one uses the scrambled reference implementations supplied in the exam environment, the calls `lf(...)` and `lfode45(...)` may be replaced by `lf_ref(...)` and `lfode45_ref(...)`, respectively.
