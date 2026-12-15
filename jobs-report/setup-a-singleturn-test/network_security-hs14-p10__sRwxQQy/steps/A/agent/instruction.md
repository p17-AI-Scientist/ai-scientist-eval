You are taking a written university "Network Security" exam.

# Topic: Cross Site Scripting (XSS) (7 points)

## Problem context

friendly.com is a social network website with the following properties:
- A user cannot know who visited his profile.
- When a user logs in, his username is displayed for him at the corner of the page.
- The logout button leads to friendly.com/logout which logs the user out.

Eve, a malicious and curious user, discovered that she can include HTML content in the *about me* section of her profile page that is displayed to users who view her profile.

## Question A: Privacy Violation (2 points)

How can Eve discover the usernames of the users visiting her profile?

## How to submit

Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.
