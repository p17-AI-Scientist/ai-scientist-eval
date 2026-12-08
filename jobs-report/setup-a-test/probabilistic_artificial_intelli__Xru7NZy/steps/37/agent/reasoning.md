We need answer. Need decide true false. Policy iteration complexity: strong polynomial? For finite MDP, policy iteration converges in finite number iterations, but number may be exponential? I recall policy iteration complexity is not known to be polynomial in general; there are exponential lower bounds? Let's reason.

Question: "For an MDP with n<∞ states, m<∞ actions, and discount factor γ∈[0,1), policy iteration converges to an optimal policy in a number of iterations that is polynomial in n and m." True/False.

In classic RL theory, policy iteration often has no polynomial guarantee; value iteration converges in polynomial time? Actually value iteration exponential? Let's recall: Policy iteration: Howard's algorithm. Number of iterations bounded by m^n (number of deterministic policies). It can be exponential. There are examples requiring exponential iterations (Fearnley 2010? Policy iteration exponential). Thus false.

Need output JSON only.