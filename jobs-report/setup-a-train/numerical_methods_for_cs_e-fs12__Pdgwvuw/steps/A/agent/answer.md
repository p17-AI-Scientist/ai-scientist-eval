Let \(h=T/N\). For \(\mathbf v_0=\mathbf 0\), the initial condition for the staggered velocities gives
\[
\frac{\mathbf v_{1/2}+\mathbf v_{-1/2}}2=\mathbf v_0=\mathbf 0
\quad\Longrightarrow\quad
\mathbf v_{-1/2}=-\mathbf v_{1/2}.
\]
Using the first equation of (3) at \(j=0\),
\[
\frac{\mathbf v_{1/2}-\mathbf v_{-1/2}}h=\mathbf f(\mathbf y_0),
\]
so
\[
\frac{2\mathbf v_{1/2}}h=\mathbf f(\mathbf y_0)
\quad\Longrightarrow\quad
\mathbf v_{1/2}=\frac h2\mathbf f(\mathbf y_0),
\]
which is the hint. Then
\[
\mathbf y_1=\mathbf y_0+h\mathbf v_{1/2}.
\]
For \(j=1,\dots,N-1\), we compute
\[
\mathbf v_{j+1/2}=\mathbf v_{j-1/2}+h\mathbf f(\mathbf y_j),
\qquad
\mathbf y_{j+1}=\mathbf y_j+h\mathbf v_{j+1/2}.
\]
Thus only the current position and the current half-step velocity must be stored, so the memory usage is \(O(d)\), independent of \(N\).

```matlab
function yfinal = lf(f, y0, T, N)
% LF  Leapfrog single-step method for y'' = f(y), y(0)=y0, y'(0)=0.
% Uses N uniform timesteps on [0,T].

    h = T / N;

    y = y0;
    vhalf = (h / 2) * f(y);   % v_{1/2}

    % First step: y_0 -> y_1 using v_{1/2}
    y = y + h * vhalf;

    % Remaining steps: for j = 1,...,N-1
    for j = 1:(N-1)
        vhalf = vhalf + h * f(y);   % v_{j+1/2}
        y = y + h * vhalf;          % y_{j+1}
    end

    yfinal = y;
end
```
