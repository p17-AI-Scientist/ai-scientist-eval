We need answer. Need determine false statement among options for ergodic Markov chain finite states. Need parse. "Which one is false?" likely single answer. Need identify false.

Option A: For every state x, lim P(X_N=x)>0. For ergodic chain, limiting distribution is stationary positive for all states if chain irreducible. Ergodic finite implies irreducible and aperiodic, so limiting probs >0 for all states. True.

B: No row of Lambda can contain number 1. Need examine. Transition matrix row sums 1, entries nonnegative. A row can contain 1 if there is a deterministic transition from that state to one next state. Is that allowed in ergodic? Ergodic Markov chain can have a row with 1? If a row has 1 at j, then if j? Could still be aperiodic/irreducible if from others enter and eventually leave? Wait if row i has 1 at j, state i always goes to j. Self-loop at j could have? For irreducibility, need path from j to i. It can, yes. For aperiodicity maybe possible. Example states 1,2: transition 1->2 with prob1; 2->1 with prob1. This chain is irreducible but periodic period 2, not ergodic (depending definition ergodic = irreducible+aperiodic). But can make 3 states: 1->2 (row with 1), 2->3, 3->1? periodic 3. Need aperiodic: row i=1 to 2 deterministic; 2->1 with .5, 2->3 with .5; 3->1 with 1? Need check irreducible and aperiodic. States {1,2,3}: Λ:
1->2 prob1 (row contains 1)
2->1 prob1/2, 2->3 prob1/2
3->1 prob1
Is irreducible: 1->2->3->1 yes. Aperiodic? Need period gcd lengths return to 1. 1->2->1 length2; 1->2->3->1 length3; gcd(2,3)=1, aperiodic. Row 1 contains 1. So B false if "No row can contain 1" universal. But is there convention transition matrix entries are in (0,1)? No, Markov chain can have 1. Ergodicity doesn't prohibit row with 1? Let's verify ergodic Markov chain maybe could be required all entries positive? No, ergodic Markov chain can have zero entries. So B seems false.

C: stationary distribution doesn't depend on X1. True because stationary distribution intrinsic to transition matrix; limiting distribution independent initial for ergodic.

D: If transition matrix doubly stochastic, stationary distribution uniform over states. For finite irreducible? If doubly stochastic and stationary? Uniform is stationary: πΛ =? Column sums 1 implies uniform left eigenvector: (1/n) 1^T Λ = (1/n)1^T because each column sum=1. So uniform stationary. If unique ergodic, yes. True. Even if not irreducible, uniform may be stationary not unique; but statement says "the stationary distribution is the uniform distribution over states" under ergodic plus doubly stochastic; stationary unique and uniform. True.

Question says "Which one of following statements is false?" likely answer B. Need ensure option A wording "For every state x, lim P(X_N=x)>0". Depending chain may not have converged? Ergodic ensures limiting distribution exists and positive on all states for irreducible finite. Yes true.

Need output JSON exact.