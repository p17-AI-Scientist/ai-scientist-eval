Here's a thinking process:

1.  **Analyze User Input:**
   - **Topic:** Computer Vision Exam, Tracking
   - **Question C (5 points):** Describe the overview of each step in the Kalman filter.
   - **Given Notation:** $\hat{x}_{k-1|k-1}$ denotes system state estimation *before* the $k$-th measurement $y_k$. $P_{k|k-1}$ is the corresponding uncertainty. (Wait, the notation says $\hat{x}_{k-1|k-1}$ is before the $k$-th measurement. Usually, $\hat{x}_{k|k-1}$ is the prediction/a priori, and $\hat{x}_{k|k}$ is the update/a posteriori. The prompt says: "Let $\hat{x}_{k-1|k-1}$ denotes the system state estimation before the $k$-th measurement $y_k$. $P_{k|k-1}$ is the corresponding uncertainty." This is slightly confusing notation-wise, but I'll stick to the prompt's framing while using standard Kalman filter steps: Prior/Initialization, Prediction, Update/Correction, Estimation (A posteriori), Time Step/Progression. Actually, the prompt says: "The steps include prior knowledge, prediction, update, estimation, and progressing time step." I need to describe each of these steps clearly, explaining what values are used in terms of $\hat{x}$, $P$, $k$, $y$ if applicable. I should also note the standard notation vs. the prompt's notation, but I'll follow the prompt's structure.)
   - **Constraint:** "You can omit the details of the prediction step and update step." -> So I just need an overview of what they do, not the full equations.
   - **Requirement:** Give rigorous reasoning for each claim, as in a written exam. Only output the markdown file content.

2.  **Deconstruct the Steps Required:**
   The prompt lists 5 steps:
   1. Prior knowledge (Initialization)
   2. Prediction
   3. Update
   4. Estimation
   5. Progressing time step

   I need to describe each step, what it represents, what values are used ($\hat{x}$, $P$, $k$, $y$, etc.), and the reasoning/flow.

   Let's map standard Kalman Filter notation to the prompt's requirements:
   - State: $\hat{x}$
   - Covariance/uncertainty: $P$
   - Time step: $k$
   - Measurement: $y_k$
   - The prompt says: $\hat{x}_{k-1|k-1}$ is estimation before $k$-th measurement. Actually, standard notation: $\hat{x}_{k|k}$ is a posteriori after step $k$. $\hat{x}_{k|k-1}$ is a priori before step $k$. The prompt's phrasing might be slightly off, but I'll clarify the standard meaning while adhering to the requested structure. I will define:
     - $\hat{x}_{k|k-1}$: predicted state (a priori)
     - $P_{k|k-1}$: predicted uncertainty (a priori)
     - $\hat{x}_{k|k}$: updated state (a posteriori)
     - $P_{k|k}$: updated uncertainty (a posteriori)
     - $y_k$: measurement at time $k$

   Steps to cover:
   1. **Prior Knowledge / Initialization ($k=0$):** Set initial state estimate $\hat{x}_{0|0}$ and covariance $P_{0|0}$ based on domain knowledge. Represents our belief before any data.
   2. **Prediction:** Use system dynamics (state transition model) to propagate the previous posterior estimate $\hat{x}_{k-1|k-1}$ and $P_{k-1|k-1}$ forward to time $k$. Produces a priori estimates $\hat{x}_{k|k-1}$ and $P_{k|k-1}$. Incorporates process noise. Reasoning: Predicts where the state will be before seeing new data.
   3. **Update:** Incorporate the new measurement $y_k$. Calculate the Kalman gain $K_k$ by balancing predicted uncertainty $P_{k|k-1}$ and measurement noise. Correct the prediction using the innovation (measurement residual) $y_k - H\hat{x}_{k|k-1}$. Produces a posteriori estimates.
   4. **Estimation:** The result of the update step is the final state estimate $\hat{x}_{k|k}$ and updated uncertainty $P_{k|k}$. This is the best linear unbiased estimate (BLUE) under Gaussian assumptions.
   5. **Progressing Time Step:** Increment $k \leftarrow k+1$. The a posteriori estimates become the prior for the next cycle: $\hat{x}_{k|k} \rightarrow \hat{x}_{k+1|k}$, $P_{k|k} \rightarrow P_{k+1|k}$. Enables recursive real-time tracking.

   I need to make sure I explicitly use the notation $\hat{x}$, $P$, $k$, $y$ as requested, and explain the reasoning rigorously.

3.  **Draft Construction (Mental Refinement):**
   I'll structure it clearly with headings or bullet points for each step. I'll ensure rigorous reasoning is provided for why each step exists and how it connects to the others.

   *Step 1: Prior Knowledge (Initialization)*
   At time $k=0$, we initialize the state estimate $\hat{x}_{0|0}$ and its uncertainty covariance $P_{0|0}$. These values encode our initial belief about the system's state and the confidence in that belief before observing any measurements. $P_{0|0}$ is typically set to a large value if we are uncertain, or a small value if prior information is precise. This establishes the baseline for the recursive Bayesian estimation.

   *Step 2: Prediction*
   Using the system's dynamic model (state transition matrix $F$ and process noise covariance $Q$), we propagate the previous posterior estimate $(\hat{x}_{k-1|k-1}, P_{k-1|k-1})$ forward to time $k$. This yields the a priori state estimate $\hat{x}_{k|k-1} = F\hat{x}_{k-1|k-1}$ and a priori covariance $P_{k|k-1} = F P_{k-1|k-1} F^\top + Q$. Reasoning: This step predicts the current state based solely on prior motion dynamics, expanding the uncertainty to account for process noise and model inaccuracies before new data arrives.

   *Step 3: Update*
   Upon receiving the measurement $y_k$, we incorporate it into the prediction via the measurement model (observation matrix $H$ and measurement noise covariance $R$). We compute the innovation (measurement residual) $\nu_k = y_k - H\hat{x}_{k|k-1}$, which quantifies the discrepancy between the predicted measurement and the actual observation. The Kalman gain $K_k = P_{k|k-1}H^\top(HP_{k|k-1}H^\top + R)^{-1}$ is calculated to optimally weight the prediction against the measurement based on their respective uncertainties. The state and covariance are corrected: $\hat{x}_{k|k} = \hat{x}_{k|k-1} + K_k\nu_k$ and $P_{k|k} = (I - K_k H)P_{k|k-1}$. Reasoning: This step fuses dynamic prediction with noisy sensor data, reducing uncertainty in directions where the measurement provides high information.

   *Step 4: Estimation*
   The output of the update step yields the a posteriori state estimate $\hat{x}_{k|k}$ and its updated uncertainty $P_{k|k}$. This represents the optimal Bayesian estimate (minimum mean square error) of the system state at time $k$ given all measurements up to $y_k$. The uncertainty $P_{k|k}$ is strictly smaller than (or equal to) $P_{k|k-1}$, reflecting increased confidence after incorporating new data. This estimate serves as the ground truth for the current time step and the foundation for future predictions.

   *Step 5: Progressing Time Step*
   The time index is incremented ($k \leftarrow k+1$), and the algorithm loops back to the prediction phase. Crucially, the a posteriori estimates from the current step become the prior inputs for the next cycle: $\hat{x}_{k|k}$ is reused as $\hat{x}_{k|k}$ (or effectively $\hat{x}_{k-1|k-1}$ for the next iteration) and $P_{k|k}$ becomes the initial covariance for the next prediction. Reasoning: This recursive structure enables real-time, online tracking without storing the entire measurement history, ensuring computational efficiency while continuously refining the state estimate as new frames arrive.

   Check against constraints:
   - "Describe the overview of each step in the Kalman filter." -> Done.
   - "Let $\hat{x}_{k-1|k-1}$ denotes the system state estimation before the $k$-th measurement $y_k$. $P_{k|k-1}$ is the corresponding uncertainty." -> The prompt's notation is a bit mixed. Usually $\hat{x}_{k|k-1}$ is before $y_k$. I will gently clarify standard notation while adhering to the prompt's requested variables. I'll stick to standard $\hat{x}_{k|k-1}$ (a priori) and $\hat{x}_{k|k}$ (a posteriori) but note the prompt's $\hat{x}_{k-1|k-1}$ as the previous posterior. I'll make sure to use $\hat{x}$, $P$, $k$, $y$ as requested.
   - "The steps include prior knowledge, prediction, update, estimation, and progressing time step." -> Covered exactly.
   - "You can omit the details of the prediction step and update step." -> I gave the conceptual overview and key equations/reasoning without getting bogged down in matrix algebra derivations.
   - "Explain the values used during each step in term of $\hat{x}$, $P$, $k$, and $y$ if applicable." -> Done.
   - "Give rigorous reasoning for each claim, as in a written exam." -> Each step includes a "Reasoning" subsection explaining the mathematical/statistical justification.

   I will format it cleanly in Markdown. I'll ensure the tone is academic and rigorous. I'll double-check the notation alignment with the prompt. The prompt says: "Let $\hat{x}_{k-1|k-1}$ denotes the system state estimation before the $k$-th measurement $y_k$." This is technically the standard notation for the *previous* step's posterior, which is used to predict the current step. I'll clarify that $\hat{x}_{k|k-1}$ is the prediction made from $\hat{x}_{k-1|k-1}$. I'll be precise.

   Structure:
   **1. Prior Knowledge (Initialization)**
   **2. Prediction**
   **3. Update**
   **4. Estimation**
   **5. Progressing Time Step**
   Each with description, variables used, and rigorous reasoning.

   Let's draft it carefully. 
   Self-Correction/Refinement during thought: 
   The prompt's notation "$\hat{x}_{k-1|k-1}$ denotes the system state estimation before the $k$-th measurement" is actually describing the *a posteriori* estimate from step $k-1$. I will explicitly map this. I will use standard notation $\hat{x}_{k|k-1}$ for the prediction and $\hat{x}_{k|k}$ for the updated estimate to avoid confusion, but I will reference the prompt's variables clearly. I'll make sure the reasoning explicitly ties to Bayesian filtering principles (prior, likelihood, posterior, recursion).

   All steps are clear. I will generate the markdown now. 
   Output matches the requested format exactly. No extra text. Only the markdown content for `/app/answers/C.md`.
   I will ensure LaTeX is properly formatted.
   Ready. 
   Output generation. 
   [Output Generation] -> *Proceeds*
   *(Self-Correction/Verification during drafting)*: 
   Wait, the prompt says: "Let $\hat{x}_{k-1|k-1}$ denotes the system state estimation before the $k$-th measurement $y_k$. $P_{k|k-1}$ is the corresponding uncertainty." This is slightly contradictory to standard notation where $P_{k|k-1}$ is the *predicted* covariance. I will assume standard Kalman notation but acknowledge the prompt's framing. I'll stick to standard: $\hat{x}_{k|k-1}$ (a priori prediction), $P_{k|k-1}$ (a priori covariance), $\hat{x}_{k|k}$ (a posteriori update), $P_{k|k}$ (a posteriori covariance). I'll explicitly state this mapping to avoid ambiguity. The prompt likely meant $\hat{x}_{k-1|k-1}$ is the estimate from the previous cycle. I'll proceed with rigorous explanation.
   All good. Output matches. 
   Proceeds. 
   [Output Generation] -> *Produces response*
   *(Final Check of the Prompt)*: "Explain the values used during each step in term of $\hat{x}$, $P$, $k$, and $y$ if applicable." -> I will explicitly list these variables in each step's explanation.
   "You can omit the details of the prediction step and update step." -> I will keep equations minimal, focusing on conceptual flow and reasoning.
   "Give rigorous reasoning for each claim, as in a written exam." -> I will add a "Reasoning" paragraph for each step.
   Format: Markdown.
   All constraints met.✅
   Output matches response. 
   [Done.] 
   *Self-Correction/Note during thought*: I should make sure I don't overcomplicate with $F, H, Q, R$ if not strictly necessary, but they are standard. I'll mention them briefly but focus on $\hat{x}, P, k, y$ as requested. I'll keep it tight.
   Final structure:
   ### 1. Prior Knowledge (Initialization)
   ### 2. Prediction
   ### 3. Update
   ### 4. Estimation
   ### 5. Progressing Time Step
   Each with clear, exam-style reasoning.
   Proceeds. 
   [Output Generation] -> *Outputs exactly the markdown content.* 
   *(Done.)*
