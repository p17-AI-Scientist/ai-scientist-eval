# Earlier parts of this exam question

This question has earlier parts, already answered. The parts below were judged relevant to the part you are answering now. Each gives that part's question and the answer that was submitted for it. The problem setup they establish applies to your part too. Earlier parts not shown were judged irrelevant; do not assume they did not exist.

## Earlier part 1

You are taking a written university "Network Security" exam.

# Topic: Email Spam (5 points)

## Problem context

Answer the following questions regarding greylisting.

## Question 1 (1 point)

Briefly explain how greylisting works.

## How to submit

Write your complete answer to `/app/answers/1.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded.


### Answer submitted for part 1

# Answer to Question 1: How Greylisting Works

Greylisting is a technique used to combat email spam by temporarily rejecting messages from unknown senders. Here's a step-by-step explanation of how it works:

1. **Initial Email Reception**: When an email is received for the first time from an unknown sender, the greylisting system notes the sender's IP address, the recipient's email address, and other relevant details.

2. **Temporary Rejection**: Instead of accepting the email immediately, the system temporarily rejects it with a '450' status code, indicating that the server is temporarily unavailable. This rejection is temporary and not a permanent failure.

3. **Retry Mechanism**: Legitimate email servers, which are configured to retry sending emails upon temporary failure, will retry sending the email after a short delay. Spam servers, on the other hand, often do not retry sending emails due to the high volume of spam they send.

4. **Acceptance on Retry**: When the legitimate email server retries sending the email, the greylisting system recognizes the sender as a known entity and accepts the email. This acceptance is based on the assumption that only legitimate servers will retry sending the email.

5. **Whitelisting**: Once an email is accepted, the sender is whitelisted, meaning future emails from this sender will be accepted immediately without temporary rejection.

By implementing greylisting, the system effectively filters out a significant portion of spam emails while ensuring that legitimate emails are eventually delivered. This method leverages the behavior of email servers to distinguish between legitimate and spam emails.
