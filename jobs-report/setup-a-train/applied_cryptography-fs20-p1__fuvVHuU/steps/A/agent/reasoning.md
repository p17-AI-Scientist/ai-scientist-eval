We need answer to A.md. Need provide sketch proof PRF MAC strongly unforgeable, concrete security bound. Need be rigorous. We need likely define strong unforgeability under chosen-message attack without verification oracle. Need account deterministic Tag=F(K,M). Strong unforgeability: adversary gets Tag oracle for messages, outputs (M*,T*) not previously? Strong means cannot forge even for queried message with new tag. Since deterministic, for queried M any correct tag is unique and already returned, so new tag for queried message impossible if PRF deterministic? But in real scheme yes deterministic: for queried message, only one tag, already given; strong forgery requires (M*,T*) not among oracle pairs. Thus if M* queried, it can't succeed because T* would equal old tag if valid. In random function too. Need prove PRF implies strong MAC.

Need formulate bound. Let SuF-CMA advantage Adv^suf-cma_MAC(A)=Pr[Exp=1]. Construct B PRF adversary with oracle either F(K,·) or random R(·), simulates MAC to A: on query M, return O(M); A outputs (M*,T*). B? Need decide output maybe runs A and if A forgery valid under O? But B's oracle for PRF game returns something. Need distinguish. Standard reduction argue if A succeeds against PRF scheme then if M* not queried, T*=F(K,M*) with high prob; B can use A to distinguish? Need B output? In PRF game B must guess b. Common proof via event forgery under random function has negligible probability. Bound Adv_suf = Pr[G0 succeeds] ≤ Pr[G1 succeeds] + Adv_PRF(B). In G1 random function, if M* not queried, output T* equals R(M*) with prob 1/|T|. If M* queried, strong forgery cannot occur since T* would equal previous tag if valid? Let's carefully account. In game, adversary can query M and receives R(M). At output, if M*=queried and T*=R(M*), pair (M*,T*) equals earlier oracle answer. Strong forgery excludes exact pair already returned, so cannot succeed. If adversary outputs duplicate exact pair not success. If outputs same M with different T, T != R(M) likely (unless T equal? If different not equal), not valid. So success only if M* unqueried and T*=R(M*) (assuming random function but note domain finite; random function may have collisions across distinct inputs; if M* unqueried and T equals R(M*) maybe probability 1/|T| if T* fixed independent? Since R(M*) not revealed; condition on prior queries (not including M*), R(M*) uniform in T. Yes.

Thus Pr[G1 success] ≤ 1/|T|. This gives Adv ≤ Adv_PRF(B)+1/|T|. But is B efficient? B receives oracle O; simulates A with O as Tag. At end if A outputs valid? To distinguish, need know if forgery valid; B doesn't know secret but can check if M* was queried and T* equals oracle response? For random/PRF? If M* unqueried, B does not know O(M*) unless can query after? In PRF game B can query O(M*) after A outputs, but then if O(M*)=T*, B can output 1? However outputting 1 if T*=O(M*) for unqueried. For b=1 (PRF), if A successful then T*=F(M*) so B outputs 1. For b=0, if A outputs (M*,T*) and B queries O(M*), probability T*=O(M*) is 1/|T|. This works but introduces 1/|T|. We already have. Alternatively B can output based on a validity check including query O(M*) and if match. Bound maybe Adv ≤ Adv_PRF(B)+1/|T| with B? Need avoid double count.

Standard proof: define G0 real. G1 random. Difference ≤ Adv_PRF(B) via B simulates. In G1 success ≤1/|T|. So done. B just returns 1 if A would output valid? But B in PRF game must distinguish oracle is PRF vs random. It can simulate A and at end needs decide. A's output validity is not checkable for unqueried unless can query after? In indistinguishability game, B can make queries adaptively and can query M* after A output. If T*=O(M*) and M* not previously queried, B can decide maybe output 1 (guess PRF). But for b=0, if T*=O(M*) also occurs 1/|T|. Analysis of B's advantage not equal Pr[G0]-Pr[G1] but Pr[G0 success] - Pr[G1 success]? Let's compute B: Simulate A until output (M*,T*). If M* was queried: could check if T* equals recorded tag? If yes, that's duplicate? But strong excludes; we can ignore. If M* unqueried, query O(M*), output 1 iff O(M*)=T*. Under b=1, if A success in G0? Wait if A is run with real PRF, B queries O(M*) after A; if A's T*=F(M*), yes B=1. If A not success, B may still output 1 if T*=F(M*) (which is exactly success for unqueried). Under b=1, B outputs 1 iff A's output is a valid forgery (for unqueried; if queried and new? impossible). So Pr[B=1|b=1]=Pr[G0 success] (assuming define A's success). Under b=0, B outputs 1 iff A (with random oracle) outputs T*=R(M*) for unqueried M*, probability = Pr[G1 success]? For a random function, if A queried M*, valid strong forgery impossible due duplicate? But B could output 1 if M* queried and T* equals O(M*)? That is duplicate and not strong success. If B outputs 1 for duplicate then mismatch. Need B only consider unqueried. If queried, B can check if T*=recorded; but success under strong false. Should output 0 in that case. For b=0 and unqueried, B outputs 1 iff T*=R(M*), which equals A success in G1. So Pr[B=1|b=0]=Pr[G1 success]? Wait G1 success includes only unqueried match. Yes. Then Adv_PRF(B)=Pr[B=1|b=1]-Pr[B=1|b=0]=Pr[G0 success]-Pr[G1 success], exactly. Great. But B needs decide if M* queried; yes recorded. If M* queried and T* not equal? For G0, strong success impossible? Wait strong forgery could be for queried M with T* different from returned, but if T*=F(K,M*) then equals returned deterministic. If different, not valid. So no. B output 0 for queried always. Under b=0 also no success. Good. Bound exact? Adv_suf(A) = Pr[G0 success] = Pr[G1 success]+Adv_PRF(B) ≤ 1/|T|+Adv_PRF(B). Since G1 success ≤ 1/|T|. But note B's advantage is exactly difference if A succeeds? Let's re-evaluate: B outputs 1 iff M* unqueried and O(M*)=T*. Under b=1, this is exactly A success? A success requires M* not previously queried and T*=F(M*) (since queried impossible valid strong). Yes. Under b=0 same. So B's prob 1 under b=1 = Pr[G0 A succeeds], under b=0 = Pr[G1 A succeeds]. Thus Adv_PRF(B) = Adv_real(A) - Pr[G1 A succeeds]. Then Adv_real = Adv_PRF(B)+Pr[G1]. ≤ Adv_PRF(B)+1/|T|. Nice. However subtle: B queries O(M*) after A output; in PRF game, if A had already queried M*, B output 0; if unqueried, query. This is allowed. A may make repeated queries; if M* was queried at any time, strong invalid. Good.

Need define PRF advantage: Adv^prf_F(B)=|Pr[B^{F(K,·)}=1]-Pr[B^{R(·)}=1]| = Pr[b=1]-Pr[b=0] maybe absolute. Since B output prob difference nonnegative? It equals Adv_real - Pr[G1]? Is that nonnegative? Adv_real≥Pr[G1]? Since PRF indistinguishable maybe not necessarily? But yes if b=1 success probability should be at least random? Not necessarily for all A, but difference can be negative? Wait B doesn't output 1 iff A succeeds? Under b=1 probability = Pr[A succeeds under PRF]. Under b=0 = Pr[A succeeds under random]. It is possible A does worse under PRF than random, so difference negative. PRF advantage absolute. But inequality Adv_real ≤ Adv_PRF(B)+Pr[G1] holds even if difference negative? If Adv_real - Pr[G1] = Pr[PRFsuccess]-Pr[RandSuccess] ≤ |...| = Adv. So yes bound.

Need maybe mention finite message domain? Nonce-based MAC algorithms context? They ask "PRFs and nonce-based MAC algorithms". But A asks construct MAC from PRF Tag=F(K,M), strong unforgeability. Might need discuss deterministic MAC and strong unforgeability. However "nonce-based MAC" maybe encryption? Could be problem context from course? Maybe nonce-based MAC algorithms (like GMAC?) But question just PRF -> MAC. Need ensure "strongly unforgeable" in deterministic PRF: If adversary queries M, gets F(K,M), cannot produce new tag on same message because deterministic. Bound may be even better no verification oracle.

Could mention if Tag deterministic and adversary has no verification oracle, strong unforgeability is equivalent to ordinary unforgeability? Not exactly: strong forbids new (M,T), but if M unqueried any valid tag is forgery; if M queried only existing tag already known, cannot produce a different valid tag except collision F(K,M)=F(K,M) no different valid. So same as unforgeability. Bound 1/|T| for random function for unqueried M. But in real PRF, collisions could occur between distinct inputs; strong? Could adversary exploit PRF collisions? Covered by PRF advantage.

Need write rigorous proof. Terms:
- Let MAC = (KeyGen, Tag). KeyGen samples K←{0,1}^k. Tag(K,M)=F(K,M), Vrfy(K,M,T)=1 iff T=F(K,M).
- Game SuF-CMA^A (without verification):
  1. K←{0,1}^k, S←∅.
  2. A^{Tag(K,·)}. For each query M, oracle computes T=F(K,M), S←S∪{(M,T)}, returns T.
  3. A outputs (M*,T*), wins if Vrfy(K,M*,T*)=1 and (M*,T*)∉S.
Strong unforgeability advantage as above.

Could allow repeated queries and S set. If same M queried multiple times, S includes same pair. If M* queried but T* maybe old pair? It would be in S. No valid if different due deterministic.

PRF adversary B:
Given oracle O:{0,1}^k? Actually O: X→T.
- Run A, answering each Tag query M by querying O(M) and recording (M,T) in S.
- When A outputs (M*,T*):
  - If M* was queried by A (i.e., exists (M*,T)∈S), output 0.
  - Else query T'←O(M*) and output 1 iff T'=T*.
(If M* queried but how know? We can maintain set of queried messages, no need S; if duplicate, maybe if T* differs? output 0 anyway.)
This B is efficient if A is.

Then analyze:
Let G_1 (call b=1) be experiment with O=F(K,·), i.e., real MAC. Let G_0 be O=R random function. (Need consistent naming to avoid confusion with PRF bit b. Use E_real and E_rand.)
In E_real, B's output is 1 exactly when A wins: M* unqueried and T*=F(K,M*). Wait what if M* queried but T* not old? A not win; B outputs 0. If M* unqueried but T*=F(K,M*) A wins. Yes.
In E_rand, B outputs 1 exactly when M* unqueried and T*=R(M*). Is that exactly A wins? In random MAC E_rand, A wins iff M* unqueried and T*=R(M*) (or perhaps M* queried but new T? impossible valid because R deterministic; if T* = R(M*) would be same as returned and in S). So yes exactly. Thus:
Pr[B^{F(K,·)}=1] = Pr[A wins in E_real] = Adv_suf(A) (well probability).
Pr[B^{R}=1] = Pr[A wins in E_rand].
Hence Adv_suf(A)=Pr[E_real wins] = Adv_PRF_F(B)+Pr[E_rand wins] if no abs? Since Adv_PRF = |Pr1-Pr0|, and Pr1-Pr0=Adv_suf-Pr0. But wait Pr1 is exactly Adv_suf? Since E_real win probability = Adv_suf(A) yes. Pr0 = E_rand win. So Adv_suf = (Pr1-Pr0)+Pr0 ≤ Adv_PRF(B)+Pr0. Good.

Now bound Pr0≤1/|T|. Need condition: A's output M* might depend on previous R values and could choose an unqueried M* with T*. For random function, conditioned on A's view and M* not queried, R(M*) is independent uniform over T (assuming function sampled lazily) because A never queried M*. If M* queried, cannot win as argued. Therefore probability T*=R(M*) is exactly 1/|T| (if T* fixed after view? T* may be chosen based on view, but R(M*) independent uniform; probability equals 1/|T| for any T*). Thus Pr0≤1/|T|. If T finite. If messages domain huge, no issue.

Thus final bound:
Adv^{suf-cma}_{MAC}(A) ≤ Adv^{prf}_F(B) + 1/|T|.
In terms of distinguishing advantage maybe if define Adv^prf as difference without abs, same. For q queries? Does no q factor? Random function only queried q messages. The output unqueried has uniform tag. No q factor. Good.

Could there be issue if T domain {0,1}^n, |T|=2^n. Bound 2^{-n}. If MAC adversary can output M* that equals a previously queried message but with new T? Strong forgery requires pair not in S. For deterministic real scheme, any new T invalid. In random, any new T not equal R(M*) invalid except if T equals? If T equals old it's in S. So no.

Need maybe mention "nonce-based" means messages may be nonces? Could be from "MAC algorithms with nonce" may have tagging algorithm Tag(K,N,M)? Wait question says for K and M∈X define Tag(K,M)=F(K,M). It explicitly ignores nonce? Problem context "PRFs and nonce-based MAC algorithms." Maybe there is another part B. For A no nonce. Don't overcomplicate.

Need answer in Markdown. The final reply must exact content to A.md. We can provide proof. Need ensure no extra outside. Since instruction says reply only exact content of answer file. So final is Markdown.

We can include theorem, proof. Use LaTeX. Aim moderate detail. Need "rigorous reasoning for each claim, as in written exam." Include definitions and proof.

Let's draft:

# Answer to Problem 1A

Let F: {0,1}^k × X→T be a PRF. Define KeyGen samples K; Tag(K,M)=F(K,M); Vrfy(K,M,T)=1 iff T=F(K,M).

Define strong unforgeability game SuF-CMA without verification:
- K uniform, set Q empty.
- A^Tag gets tags for chosen M; append (M,Tag(K,M)).
- wins if Vrfy(K,M*,T*)=1 and (M*,T*)∉Q.
Adv = Pr[Win].

Because Tag deterministic, if M* was queried then the only valid tag is the previously returned one, which lies in Q; hence a winning output must have M* unqueried.

Construct PRF adversary B_F^A with oracle O:
simulate A; for each tag query M, set T=O(M), record (M,T), return T. On output (M*,T*): if M* was queried, output 0. Otherwise query T'=O(M*) and output 1 iff T'=T*.
This B is efficient.

Let Game Real be B's oracle F(K,·), Game Rand be random function R. In Real, B outputs 1 exactly when A wins; because if M* unqueried and T*=F(K,M*), and if queried B outputs 0 and A cannot win. In Rand, B outputs 1 exactly when A wins in random scheme. Therefore
Pr[Win_Real] = Pr[B^F=1],
Pr[Win_Rand] = Pr[B^R=1].
Wait check: In Real, B output 1 exactly when A wins, so Pr[B^F=1] = Pr[Win_Real]. Good.
Then:
Adv_suf(A)=Pr[Win_Real] = (Pr[B^F=1]-Pr[B^R=1]) + Pr[Win_Rand] ≤ Adv_prf_F(B)+Pr[Win_Rand],
where Adv_prf_F(B)=|Pr[B^F=1]-Pr[B^R=1]|. Need if difference negative then inequality as above? Since Pr[Win_Real] = Pr[B^F=1], and Pr[Win_Rand]=Pr[B^R=1], so difference = Pr[Win_Real]-Pr[Win_Rand]. This is ≤ |...|. Thus yes.

It remains bound random. In Rand, if M* was queried, A cannot win. Conditional on all oracle answers and on M* being unqueried, the value R(M*) is independent uniform over T. Thus for any T* chosen, Pr[T*=R(M*)]=1/|T|. Hence Pr[Win_Rand]≤1/|T|.

Therefore Adv_suf(A) ≤ Adv_prf_F(B)+1/|T| = Adv_prf_F(B)+2^{-n} if T={0,1}^n.

Need check equality in real: B output 0 if queried, but A could win if M* queried and T* different but F(K,M*) collision? Wait deterministic: if M* queried, oracle returned T0=F(K,M*). A wins if T*=F(K,M*) and (M*,T*)∉Q. If T*=F(K,M*)=T0, then (M*,T*) = (M*,T0)∈Q, not win. If T*≠T0, T* not F, not valid. So no win. Good.

Potential issue: if A queries M* multiple times? Same T0, pair same; not win. Good.

Maybe include that B after A outputs and M* unqueried queries oracle. Is this allowed? Yes. In PRF game B can make queries before or after? Usually interactive adversary can make arbitrary queries; after A finishes B can still query oracle (unless definition restrict? No, B controls queries; it can query at any time until output). Good.

Need mention if domain X finite and random function sampled upfront, R(M*) not queried is independent uniform even conditional on prior values. Yes.

Could include "The reduction loses no factor in q; this is because only final challenge at an unqueried point matters." Not needed.

Need maybe note "strongly unforgeable" under chosen-message attack without verification oracle. We did.

Let's final with title and concise proof.