We need to output the Jacobian matrix (gradient) of f: R^2 → R, f(x,y)= e^{sin x + y^2}. The Jacobian is a 1×2 matrix (gradient row) or column? Usually Jacobian of scalar function is gradient as row vector: [∂f/∂x, ∂f/∂y]. Provide both.

Compute partial derivatives:

∂f/∂x = e^{sin x + y^2} * cos x (by chain rule derivative of sin x = cos x).

∂f/∂y = e^{sin x + y^2} * 2y.

Thus Jacobian matrix J_f(x,y) = [ e^{sin x + y^2} cos x , 2y e^{sin x + y^2} ].

If column vector: [[ e^{sin x + y^2} cos x ], [ 2y e^{sin x + y^2} ]].

Provide reasoning. Output in Markdown.