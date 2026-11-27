---
name: support-to-article
description: Turn a solved support conversation into a help article draft that answers the same question for the next customer. Use when someone pastes a support thread and asks for an article, a doc or a help page.
---

# Support conversation to help article

## Steps

1. Find the customer's real question. It is often not the first message.
2. Find the answer that solved it. Ignore guesses that did not work.
3. Write a help article with:
   - a title phrased the way a customer would search for it,
   - a one-sentence summary of the answer,
   - numbered steps, one action each, naming buttons exactly as the product shows them,
   - a short "If that didn't work" section for the other causes the conversation ruled out.
4. Remove every name, email address, order number and account detail from the conversation.

## Output

Return the article as `article.md`. In your reply, list:

- what you removed for privacy,
- any step you inferred rather than read in the conversation, so a person can confirm it.
