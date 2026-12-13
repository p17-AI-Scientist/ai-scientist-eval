We need to determine true/false statement.

Statement: For large/continuous state spaces, computing Q-values for every (x,a) infeasible. Common approach parametrize Q(x,a;θ). For each transition, basic Q-learning updates θ w.r.t loss l(θ; x,a,r,x'). This basic algorithm is typically rather slow. DQN aims to accelerate learning by using loss L(θ; D) = sum over dataset D of l(θ; ...) that depends on dataset rather than single transition.

Is that true? DQN uses experience replay: sample minibatch from replay memory, compute loss over batch, which indeed depends on dataset rather than single transition. This helps stability and efficiency. So statement seems true.

Thus answer: A.

We output JSON: {"selected":"A"}

