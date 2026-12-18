--- 
name: Exam question on Support Vector Machines 
description: The user is asked to fit a linear support vector machine with parameters \boldsymbol{w} \in \mathbb{R}^2 and b \in \mathbb{R} to minimize a given objective function. 
type: project 
category: project_introduction 
keywords: 
  - "Support Vector Machines" 
  - "linear support vector machine" 
  - "objective function" 
  - "gradient computation" 
usage_scenarios: 
  - "Understanding the specific details of the exam question" 
  - "Providing guidance on solving the problem" 
  - "Explaining the concepts related to Support Vector Machines" 
--- 

The user is asked to fit a linear support vector machine with parameters \boldsymbol{w} \in \mathbb{R}^2 and b \in \mathbb{R} to minimize the following objective function: 

L(\boldsymbol{w}, b, \mathcal{D}) = \frac{1}{2}\|\boldsymbol{w}\|_2^2 + \sum_{i \in \mathcal{D}} \max \left\{0, 1 - y_i \left(\boldsymbol{w}^\top \boldsymbol{x}_i + b\right)\right\} 

The user is provided with a dataset and specific points A and B to compute the gradient of the loss function.