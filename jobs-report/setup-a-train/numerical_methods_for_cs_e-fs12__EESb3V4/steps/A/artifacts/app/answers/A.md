# Question A: Memory-efficient implementation of the leapfrog single-step method

For the initial condition \(\mathbf v_0=\dot{\mathbf y}(0)=0\), the hint gives the first half-step velocity as
\[
\mathbf v_{\frac12}
= \mathbf v_0+\frac{h}{2}\mathbf f(\mathbf y_0)
= \frac{h}{2}\mathbf f(\mathbf y_0).
\]
This is consistent with the averaging condition in (3): using the hint and \(\mathbf v_0=0\), one obtains
\[
\mathbf v_{-\frac12}=-\frac{h}{2}\mathbf f(\mathbf y_0),
\]
so
\[
\frac{1}{2}\left(\mathbf v_{\frac12}+\mathbf v_{-\frac12}\right)=0.
\]
Then the first position update is
\[
\mathbf y_1
= \mathbf y_0 + h\mathbf v_{\frac12}
= \mathbf y_0+\frac{h^2}{2}\mathbf f(\mathbf y_0).
\]
For \(j=1,\dots,N-1\), the scheme is applied as
\[
\mathbf v_{j+\frac12}
= \mathbf v_{j-\frac12}+h\mathbf f(\mathbf y_j),
\qquad
\mathbf y_{j+1}
= \mathbf y_j+h\mathbf v_{j+\frac12}.
\]
Thus only the current position \(\mathbf y_j\) and the current half-step velocity
\(\mathbf v_{j+\frac12}\) need to be stored. No time history is required, so the memory usage is independent of \(N\).

```matlab
function yfinal = lf(f, y0, T, N)
    % Leapfrog method for y'' = f(y), y(0)=y0, y'(0)=0,
    % using N uniform timesteps on [0,T].
    %
    % Memory usage is O(size(y0)), independent of N.

    if N < 1
        error('N must be a positive integer.');
    end

    h = T / N;

    y = y0;

    % First half-step velocity: v_{1/2} = v_0 + h/2 f(y_0), with v_0 = 0.
    vhalf = (h / 2) * f(y0);

    % First full position step: y_1 = y_0 + h v_{1/2}.
    y = y + h * vhalf;

    % Remaining N-1 steps.
    for j = 1:(N - 1)
        vhalf = vhalf + h * f(y);   % v_{j+1/2} from v_{j-1/2}
        y = y + h * vhalf;          % y_{j+1} from y_j
    end

    yfinal = y;
end
```

After the initial construction of \(\mathbf y_1\), the loop performs exactly \(N-1\) additional updates, so the final value returned is the approximation to \(\mathbf y_N\approx \mathbf y(T)\).
