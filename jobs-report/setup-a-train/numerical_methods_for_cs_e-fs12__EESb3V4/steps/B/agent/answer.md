Let
\[
\mathbf y_1(t)=\mathbf y(t),\qquad \mathbf y_2(t)=\dot{\mathbf y}(t).
\]
Then the second-order IVP (4) is equivalent to the first-order system
\[
\dot{\mathbf y}_1=\mathbf y_2,\qquad
\dot{\mathbf y}_2=\mathbf f(\mathbf y_1),
\]
with initial conditions
\[
\mathbf y_1(0)=\mathbf y_0,\qquad
\mathbf y_2(0)=\dot{\mathbf y}(0)=0.
\]
Therefore, if \(\mathbf y_0\in\mathbb R^d\), the state vector passed to `ode45` is
\[
\mathbf z=
\begin{pmatrix}
\mathbf y_1\\[2pt]
\mathbf y_2
\end{pmatrix}
\in\mathbb R^{2d},
\]
with initial value
\[
\mathbf z(0)=
\begin{pmatrix}
\mathbf y_0\\
\mathbf 0
\end{pmatrix}.
\]
The right-hand side for `ode45` is
\[
\dot{\mathbf z}=
\begin{pmatrix}
\mathbf y_2\\[2pt]
\mathbf f(\mathbf y_1)
\end{pmatrix}.
\]
After integration, the approximation to \(\mathbf y(T)\) is the first \(d\) components of the final state returned by `ode45`.

```matlab
function yfinal = lfode45(f, y0, T)
    % Solve y'' = f(y), y(0)=y0, y'(0)=0, on [0,T]
    % using ode45. Returns an approximation to y(T).

    d = numel(y0);

    % Initial state: [y(0); y'(0)] = [y0; 0].
    z0 = [y0(:); zeros(d, 1)];

    % First-order system:
    % z(1:d)     = y
    % z(d+1:end) = y'
    rhs = @(t, z) [z(d+1:end); f(z(1:d))];

    opts = odeset('AbsTol', 1e-10, 'RelTol', 1e-8);

    [~, Z] = ode45(rhs, [0, T], z0, opts);

    % Extract y(T) and restore the original shape of y0.
    yfinal = reshape(Z(end, 1:d), size(y0));
end
```

The tolerances \(10^{-10}\) and \(10^{-8}\) are supplied through `odeset`, so `ode45` controls the local error according to the requested absolute and relative tolerances.
