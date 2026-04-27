prompt_a = """
I am a marketing manager at a retail company and we have just finished 
a three-month campaign. My team has collected customer feedback through 
an online survey and we now have about 500 responses stored in a 
spreadsheet. Each response includes the customer's age group, the 
product they purchased, their satisfaction rating from 1 to 5, and a 
short written comment. I need to present the findings to our CEO next 
Friday in a way that is easy to understand. Can you analyse this data 
for me, highlight which age groups and products have the lowest 
satisfaction scores, identify the most common complaints from the 
written comments, and summarise everything in a short paragraph I can 
use as an executive summary?
"""

prompt_b = """
Role: You are a data analyst helping a retail marketing team.
Task: Analyse customer survey data from a 3-month campaign.
Data: 500 responses containing age group, product purchased, 
satisfaction rating (1-5), and written comments.
Steps:
1. Identify age groups and products with the lowest satisfaction scores.
2. Extract the most common themes from the written comments.
3. Summarise findings in an executive summary paragraph.
Audience: CEO presentation on Friday.
Constraints: Keep the summary concise and free of technical jargon.
"""


# Task 1
# Read both prompts above carefully, then answer the questions below as comments.

# Q8a: Which prompt do you think will get a better response from an AI?
# Your answer: B

# Q8b: Give TWO reasons to support your choice.
# Your answer (Reason 1): Clearly defines the role
# Your answer (Reason 2): Breaks the task into discrete steps, reducing ambiguity

# Q8c: What is ONE strength of the prompt you did NOT choose?
# Your answer: Prompt A’s strength: It gives clear real‑world context in a natural, business‑like way


# Task 2
# Rewrite either prompt by borrowing ONE element from the other
# to make it stronger. Explain what you borrowed and why.
# Your answer:
I am a marketing manager reviewing a 3‑month campaign with 500 customer survey responses (age group, product, satisfaction score, and comments).
Please:

Identify age groups and products with the lowest satisfaction scores.
Find the most common complaints in the comments.
Write a short, easy‑to‑understand executive summary for the CEO.

What was borrowed and why

Borrowed: Step‑by‑step instructions (from Prompt B)
Why: They make the task clearer and help the AI give a complete, focused answer.