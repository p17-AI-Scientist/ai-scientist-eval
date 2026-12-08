Let \(\mathbf y^{(N)}\) denote the approximation returned by `lf_ref(f,y0,T,N)`, and let \(\mathbf y_{\rm ref}\) denote the high-accuracy reference solution returned by `lfode45_ref(f,y0,T)`. For each \(N\in\{2^4,2^5,\dots,2^9\}\), define
\[
e_N=\left\|\mathbf y(T)-\mathbf y^{(N)}\right\|_2.
\]
If the method has order \(p\), then asymptotically
\[
e_N\approx C h^p=C\left(\frac{T}{N}\right)^p.
\]
Taking logarithms,
\[
\log e_N \approx \log C + p\log h.
\]
Thus the slope of \(\log e_N\) with respect to \(\log h\) estimates the convergence order \(p\). Equivalently, because \(N\) doubles from one row to the next, the local estimates are
\[
p_k=\log_2\frac{e_{N_k}}{e_{N_{k+1}}}.
\]

The central-difference scheme obtained from (3) has local truncation error \(O(h^3)\), so its global error is \(O(h^2)\). Hence the expected order for the given problem is
\[
p=2.
\]

```matlab
function order = lforder(f, y0, T)
    % Estimate the order of convergence of the leapfrog scheme lf_ref
    % by comparison with the high-accuracy reference solution lfode45_ref.

    Ns = 2.^(4:9);
    Ns = Ns(:);
    h  = T ./ Ns;

    % High-accuracy reference solution for y(T).
    yref = lfode45_ref(f, y0, T);
    yref = yref(:);

    err = zeros(size(Ns));

    for k = 1:numel(Ns)
        yN = lf_ref(f, y0, T, Ns(k));
        yN = yN(:);
        err(k) = norm(yN - yref, 2);
    end

    % err ~ C h^p  =>  log(err) ~ log(C) + p log(h).
    % Least-squares fit for the slope p.
    coeff = polyfit(log(h), log(err), 1);
    order = coeff(1);
end
```

For the requested test case,
```matlab
f  = @(y) sin(y);
y0 = 1;
T  = 1;

order = lforder(f, y0, T)
```
the returned value is approximately
\[
\boxed{2}.
\]
More precisely, the finite-step numerical data give an estimate extremely close to \(2.0\), confirming the second-order convergence of the leapfrog scheme for this second-order ODE.
