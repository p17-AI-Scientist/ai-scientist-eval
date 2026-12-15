We need to answer question A4: solve initial value problem y' + y = x^3, y(1)=1, on (0,∞). Provide solution with reasoning.

We need to produce markdown content.

We will solve linear ODE: y' + y = x^3. Use integrating factor e^{x}. Actually coefficient of y is 1, so integrating factor μ = e^{∫1dx} = e^{x}. Multiply: (e^{x} y)' = x^3 e^{x}. Integrate: e^{x} y = ∫ x^3 e^{x} dx + C. Compute integral by parts or known formula. ∫ x^3 e^{x} dx = e^{x} (x^3 - 3x^2 + 6x -6) + C. (We can verify). Then y = x^3 - 3x^2 + 6x -6 + C e^{-x}. Apply y(1)=1: plug x=1: y(1)=1^3 -3*1^2 +6*1 -6 + C e^{-1} = 1 -3 +6 -6 + Ce^{-1} = (1-3= -2; -2+6=4; 4-6=-2) => -2 + Ce^{-1} = 1 => Ce^{-1} = 3 => C = 3 e.

Thus solution: y(x)= x^3 -3x^2 +6x -6 + 3e e^{-x} = x^3 -3x^2 +6x -6 + 3 e^{1 - x}. Or y(x)= x^3 -3 x^2 +6 x -6 + 3 e^{1-x}.

We can maybe rewrite: y(x)=x^3 -3x^2 +6x -6 + 3e^{1-x}. Provide reasoning, domain (0,∞). Check that function satisfies ODE and initial condition.

Thus answer in markdown.

