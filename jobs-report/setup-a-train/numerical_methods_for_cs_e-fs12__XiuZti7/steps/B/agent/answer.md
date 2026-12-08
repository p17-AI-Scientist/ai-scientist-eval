```matlab
function yfinal = lfode45(f, y0, T)
% LFODE45  Solve y'' = f(y), y(0)=y0, y'(0)=0, with ode45.
% Returns an approximation of y(T).

    y0 = y0(:);
    d = numel(y0);

    % First-order system: z = [y; v], where v = y'.
    % z' = [v; f(y)].
    z0 = [y0; zeros(d,1)];

    opts = odeset('AbsTol', 1e-10, 'RelTol', 1e-8);

    rhs = @(t,z) [z(d+1:end); f(z(1:d))];

    [~, Z] = ode45(rhs, [0, T], z0, opts);

    yfinal = Z(end, 1:d).';
end
```

### Justification

The second-order equation
\[
\ddot{\mathbf y}=\mathbf f(\mathbf y)
\]
is equivalent to the first-order system obtained by introducing
\[
\mathbf v=\dot{\mathbf y}.
\]
Then
\[
\dot{\mathbf y}=\mathbf v,
\qquad
\dot{\mathbf v}=\ddot{\mathbf y}=\mathbf f(\mathbf y).
\]
Writing
\[
\mathbf z=
\begin{bmatrix}
\mathbf y\\
\mathbf v
\end{bmatrix},
\]
the system becomes
\[
\dot{\mathbf z}
=
\begin{bmatrix}
\mathbf v\\
\mathbf f(\mathbf y)
\end{bmatrix}.
\]
The initial conditions are
\[
\mathbf y(0)=\mathbf y_0,
\qquad
\mathbf v(0)=\dot{\mathbf y}(0)=\mathbf 0.
\]
Therefore the initial vector for the first-order system is
\[
\mathbf z(0)=
\begin{bmatrix}
\mathbf y_0\\
\mathbf 0
\end{bmatrix}.
\]

The code forms this initial vector, integrates the first-order system on \([0,T]\) using `ode45` with absolute tolerance \(10^{-10}\) and relative tolerance \(10^{-8}\), and returns the first \(d\) components of the final state, which approximate \(\mathbf y(T)\).
