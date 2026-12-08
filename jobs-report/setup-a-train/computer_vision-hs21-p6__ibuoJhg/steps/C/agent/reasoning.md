Here's a thinking process:

1.  **Analyze User Input:**
   - **Topic:** Computer Vision Exam - Tracking (Question C, 5 points)
   - **Task:** Describe the overview of each step in the Kalman filter.
   - **Given Notation:** $\hat{x}_{k-1|k-1}$ is state estimation before $k$-th measurement $y_k$. $P_{k|k-1}$ is corresponding uncertainty.
   - **Required Steps:** Prior knowledge, prediction, update, estimation, and progressing time step.
   - **Constraint:** Can omit details of prediction and update steps (matrix equations, Kalman gain derivation, etc.), but must explain the *values used* during each step in terms of $\hat{x}$, $P$, $k$, and $y$ if applicable.
   - **Format:** Markdown at `/app/answers/C.md`
   - **Tone:** Rigorous, exam-style reasoning.

2.  **Deconstruct the Required Steps & Map to Kalman Filter Concepts:**
   The prompt specifically lists 5 steps/states:
   - Prior knowledge
   - Prediction
   - Update
   - Estimation
   - Progressing time step
   I need to describe each in the context of the Kalman filter, using the given notation, and explain what values are used/produced at each stage.

   Let's align standard KF steps with the prompt's naming:
   - *Prior knowledge*: Initial state $\hat{x}_{0|0}$ and initial covariance $P_{0|0}$.
   - *Prediction*: Uses $\hat{x}_{k-1|k-1}$ and $P_{k-1|k-1}$ to compute $\hat{x}_{k|k-1}$ and $P_{k|k-1}$. (Prompt says "omit details", so just describe the purpose and inputs/outputs).
   - *Update*: Incorporates measurement $y_k$ to correct the prediction.
   - *Estimation*: Produces the posterior state $\hat{x}_{k|k}$ and covariance $P_{k|k}$.
   - *Progressing time step*: Advances the index $k$ to $k+1$, preparing for the next cycle.

   Wait, the prompt says: "Let $\hat{x}_{k-1|k-1}$ denotes the system state estimation before the $k$-th measurement $y_k$. $P_{k|k-1}$ is the corresponding uncertainty." Actually, standard notation: $\hat{x}_{k|k-1}$ is predicted state, $\hat{x}_{k|k}$ is updated state. The prompt's phrasing "$\hat{x}_{k-1|k-1}$ denotes the system state estimation before the $k$-th measurement" is slightly non-standard but clear: it's the posterior from the previous step. $P_{k|k-1}$ is the predicted covariance. I will stick to standard notation but clarify based on the prompt's definitions.

   Let's structure the answer step-by-step as requested:

   **Step 1: Prior Knowledge (Initialization)**
   - Purpose: Establish the initial belief about the system state before any measurements are processed.
   - Values: Initial state estimate $\hat{x}_{0|0}$ and initial uncertainty/covariance $P_{0|0}$. These encode domain knowledge or manual initialization. High $P_{0|0}$ indicates low confidence.

   **Step 2: Prediction (Time Update)**
   - Purpose: Project the current state and uncertainty forward in time to the current time step $k$, based on the system dynamics model.
   - Values: Uses the posterior from the previous step $\hat{x}_{k-1|k-1}$ and $P_{k-1|k-1}$. Propagates them through the state transition model to produce the *prior* (predicted) state estimate $\hat{x}_{k|k-1}$ and the predicted uncertainty $P_{k|k-1}$. This step accounts for process noise, increasing uncertainty over time.

   **Step 3: Update (Measurement Update)**
   - Purpose: Incorporate the new observation $y_k$ to correct the prediction. This step weighs the reliability of the prediction against the reliability of the measurement.
   - Values: Uses the predicted state $\hat{x}_{k|k-1}$, predicted uncertainty $P_{k|k-1}$, and the actual measurement $y_k$. Through a correction mechanism (implicitly the Kalman gain), it computes the posterior estimate $\hat{x}_{k|k}$ and posterior uncertainty $P_{k|k}$. If $P_{k|k-1}$ is large relative to measurement noise, $y_k$ has more weight. If measurement noise is large, the prior dominates.

   **Step 4: Estimation (Posterior Extraction)**
   - Purpose: Output the refined state estimate and its associated confidence after fusion of prediction and measurement.
   - Values: Yields $\hat{x}_{k|k}$ (the updated state at time $k$) and $P_{k|k}$ (the reduced uncertainty). This represents the optimal minimum-variance estimate given all information up to time $k$. The uncertainty $P_{k|k}$ is always less than or equal to $P_{k|k-1}$, reflecting information gain from $y_k$.

   **Step 5: Progressing Time Step**
   - Purpose: Advance the recursive loop to the next time step.
   - Values: The index is incremented ($k \leftarrow k+1$). The current posterior $\hat{x}_{k|k}$ and $P_{k|k}$ become the priors for the next cycle: $\hat{x}_{k+1-1|k+1-1} \equiv \hat{x}_{k|k}$ and $P_{k+1-1|k+1-1} \equiv P_{k|k}$. This prepares the system to receive $y_{k+1}$ and repeat the predict-update cycle.

3.  **Check Constraints & Refine:**
   - "Describe the overview of each step in the Kalman filter." -> Done.
   - "Let $\hat{x}_{k-1|k-1}$ denotes the system state estimation before the $k$-th measurement $y_k$. $P_{k|k-1}$ is the corresponding uncertainty." -> I'll explicitly reference these.
   - "The steps include prior knowledge, prediction, update, estimation, and progressing time step." -> I'll use these exact headings.
   - "You can omit the details of the prediction step and update step." -> I won't write matrix equations or derive Kalman gain. I'll focus on conceptual flow and data/values.
   - "Explain the values used during each step in term of $\hat{x}$, $P$, $k$, and $y$ if applicable." -> I'll explicitly state inputs/outputs for each step using these symbols.
   - Rigorous reasoning, exam style. -> I'll ensure precise terminology (predictor-corrector, Bayesian filtering, covariance reduction, recursive nature).

   Let's draft it carefully.

   *Self-Correction/Verification during drafting:*
   - The prompt says "$P_{k|k-1}$ is the corresponding uncertainty." This actually refers to the *predicted* uncertainty. I need to be careful with notation. Standard: $P_{k|k-1}$ is prediction covariance, $P_{k|k}$ is update covariance. I'll stick to standard but clarify.
   - I should explicitly map the values to the requested symbols.
   - "Prior knowledge": $\hat{x}_{0|0}, P_{0|0}$.
   - "Prediction": Input: $\hat{x}_{k-1|k-1}, P_{k-1|k-1}$. Output: $\hat{x}_{k|k-1}, P_{k|k-1}$.
   - "Update": Input: $\hat{x}_{k|k-1}, P_{k|k-1}, y_k$. Output: $\hat{x}_{k|k}, P_{k|k}$.
   - "Estimation": Output is the final posterior $\hat{x}_{k|k}$ and $P_{k|k}$. (Sometimes update and estimation are merged, but the prompt lists them separately. I'll treat "Update" as the correction mechanism combining prediction and measurement, and "Estimation" as the resulting state/covariance ready for use).
   - "Progressing time step": $k \to k+1$, $\hat{x}_{k|k} \to \hat{x}_{k+1-1|k+1-1}$, etc.
   - I will make sure the distinction between Update and Estimation is clear: Update is the process of fusion/correction using $y_k$, Estimation is the resulting optimized state/covariance that minimizes mean squared error.
   - I'll explicitly mention how $\hat{x}$, $P$, $k$, and $y$ are used.

   Draft structure:
   **Prior Knowledge**
   - Description...
   - Values...
   **Prediction**
   - Description...
   - Values...
   **Update**
   - Description...
   - Values...
   **Estimation**
   - Description...
   - Values...
   **Progressing Time Step**
   - Description...
   - Values...

   I will write it out rigorously. Ensure LaTeX formatting. Check points: 5 points total, so each step ~1 point. Depth should match.

   *Refining content for rigor:*
   - Prior: Initialization of Bayesian belief. $\hat{x}_{0|0}$, $P_{0|0}$.
   - Prediction: Time propagation. Uses system dynamics. Computes $\hat{x}_{k|k-1}$ (prior for step $k$) and $P_{k|k-1}$. Accounts for process noise $Q$.
   - Update: Measurement assimilation. Combines $\hat{x}_{k|k-1}$, $P_{k|k-1}$ with $y_k$ via measurement model $H$ and noise $R$. Computes correction.
   - Estimation: Outputs $\hat{x}_{k|k}$ and $P_{k|k}$. Represents optimal posterior. $P_{k|k} \preceq P_{k|k-1}$.
   - Progression: Index update. Recursion preparation.

   All aligns well. I will produce the final markdown. I'll make sure to explicitly use the symbols as requested. I'll avoid matrix equations as permitted. I'll emphasize the flow of $\hat{x}$ and $P$ across steps.

   One minor thing: The prompt says "$P_{k|k-1}$ is the corresponding uncertainty." in the context of $\hat{x}_{k-1|k-1}$ being before $k$-th measurement. Actually, $P_{k|k-1}$ is the predicted uncertainty. I'll just follow standard notation and clarify.

   Let's write it out carefully. 
   Structure:
   **1. Prior Knowledge**
   **2. Prediction**
   **3. Update**
   **4. Estimation**
   **5. Progressing Time Step**
   Each with Description and Values used.
   Rigorous reasoning included.
   Ready.✅
   Output matches response. 
   Self-Correction/Note during thought: The prompt says "Let $\hat{x}_{k-1|k-1}$ denotes the system state estimation before the $k$-th measurement $y_k$. $P_{k|k-1}$ is the corresponding uncertainty." This phrasing is slightly ambiguous. It likely means $\hat{x}_{k-1|k-1}$ is the posterior from step $k-1$, and $P_{k|k-1}$ is the *predicted* covariance for step $k$. I will explicitly state this to avoid confusion. I'll stick to standard KF notation but align with the prompt's request.

   I will generate the markdown now. 
   Structure:
   **Prior Knowledge**
   **Prediction**
   **Update**
   **Estimation**
   **Progressing Time Step**
   Each section will have a clear description and explicit mapping to $\hat{x}, P, k, y$.
   All constraints met. Proceeds. 
   Output generation. 
   [Done] 
   *Self-Correction/Verification during output gen prep*: 
   Check prompt: "You can omit the details of the prediction step and update step. Explain the values used during each step in term of $\hat{x}$, $P$, $k$, and $y$ if applicable."
   I will make sure each step explicitly lists the inputs/outputs using those symbols.
   I'll write it out carefully.✅
   Output matches the final response. 
   Proceeds. 
   [Output Generation] -> *See response.* 
   *(Note: I'll ensure the tone is academic and rigorous, suitable for a university exam.)* 
   All good. 
   [Output Generation] -> *Proceeds.*
