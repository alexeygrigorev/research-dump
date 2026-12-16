# 6. Context Engineering for AI Applications

Part of the [DataCamp AI Engineering track plan](../README.md). Stage: 2. Agents. 6 lessons, 2-3 hours. Each lesson is designed for approximately 20-25 minutes.

## Summary

A speaker corrects which rehearsal they mean from Thursday to Friday. Several turns later they ask, “Can I move it?” If the assistant loses the correction, it may look up Thursday. Even when it identifies Friday, it can still give the wrong time by reusing an old booking result.

Learners start with the speaker assistant from the agent courses. They keep the facts a question needs, carry an unfinished request across a long conversation, and answer with current booking and policy information. They practice asking for a missing detail and test whether their changes improve answers within a token limit.

## Learning objectives

- Trace a wrong rehearsal answer to a missing correction or an outdated booking
- Fit booking and handbook results within a token limit while keeping the details and citation the answer needs
- Keep the speaker's reason and unfinished request available after earlier messages are dropped
- Use the speaker's latest correction and check the current booking and policy before answering a follow-up
- Ask a focused question when the intended rehearsal is unclear and explain when the booking or policy cannot be verified
- Compare two versions of the assistant on the same long conversations using answer accuracy, citations, and input tokens

## Why here

Courses 1–4 supply the chat history, handbook index, and tool calls. Learners can now change which details reach the model and see the effect on a working assistant before adding multiple agents.

## Transformation

From “I can answer a question about a rehearsal” to “I can keep the assistant accurate across a long conversation and check what each change costs in input tokens.”

## Theory or application

Theory and application

## Build details

### Syntax / functionality involved

Recorded model requests and tool calls, token counting, field selection, passage selection with citation IDs, structured summaries, Pydantic session records, and fresh tool lookups.

### How it's used in the exercises

Supply the working assistant, a booking fixture with Thursday and Friday rehearsals, the course 2 handbook index with stable section IDs, and a long conversation in which the speaker corrects the day. Include a large booking response, a long handbook section with a relevant exception, an updated booking, and follow-ups with missing facts. Supply the existing chat history and tool loop. Learners inspect a failure, change what the assistant sends to the model, and compare the starter and revised assistants on the same cases.

### Model / release

Python 3.13. Reuse the model wrapper and Pydantic dependency from the agent courses. Use the same model for all live runs. Provide a token counter and recorded tool calls, responses, and token counts for grading. Session state uses an in-memory store supplied with the exercise.

### Source material

- [RAG](02-done-build-a-rag-assistant-from-documents.md) supplies the indexed handbook and citation IDs. [Agent Basics](03-done-agent-basics.md) and [Building Agents](04-done-agent-frameworks-and-tools.md) supply the tool loop, booking lookup, and speaker assistant.
- [DeepLearning.AI and Chroma’s Context Engineering overview](https://www.youtube.com/watch?v=CUjHZlvQufk) motivates diagnosing failures from traces and pruning bulky inputs.
- [LangChain Academy’s summarization notebook](https://github.com/langchain-ai/langchain-academy/blob/main/module-2/chatbot-summarization.ipynb) demonstrates summarizing older messages while keeping a running summary.
- [Google’s long-running agents lab](https://codelabs.developers.google.com/codelabs/long-running-agents/instructions?hl=en#3) shows how a ticket agent keeps exact facts in session state while summarizing turns. The [stale-data exercise](https://codelabs.developers.google.com/codelabs/long-running-agents/instructions?hl=en#5) informs the booking refresh.
- Edureka’s [Memory Systems and Knowledge Essentials module](https://www.coursera.org/learn/develop-intelligent-ai-agents-openai#modules) lists a comparison of raw and summarized memory. The final exercise adapts that comparison to booking and citation checks.

## Lesson outline and source map

| Lesson | Title | Source |
| :---- | :---- | :---- |
| 6.1 | Diagnosing Wrong Answers in Long Chats | Course 3 tool loop and recorded requests |
| 6.2 | Keeping the Facts an Answer Needs | DeepLearning.AI and Chroma pruning approach, adapted to course 2 handbook citations |
| 6.3 | Keeping Track of an Unfinished Request | LangChain Academy running-summary notebook |
| 6.4 | Answering with Up-to-Date Information | Google session state and stale-data lab, adapted to course 4 bookings and course 2 handbook search |
| 6.5 | Asking for Missing Information | Course 3 tool loop and course 2 insufficient-evidence checks |
| 6.6 | Testing Answers in Long Conversations | Edureka’s memory comparison and the speaker assistant cases |

## Detailed lesson outline

### 6.1 Diagnosing Wrong Answers in Long Chats

Run the starter assistant on “Can I move it?” after a long rehearsal conversation. Open the saved model request immediately before the booking lookup. Compare it with the original conversation and inspect the rehearsal ID passed to the booking tool. Trace a second run where the lookup targets Friday but the answer quotes an older booking time.

**Check.** Point to the missing Friday correction in the first run and the stale tool result in the second. Identify the first step where each run goes wrong.

### 6.2 Keeping the Facts an Answer Needs

Given the booking result and the handbook section returned for “how to move a rehearsal booking,” write a function that sends a smaller version to the model. Keep the booking ID and time. Use the supplied paragraph scorer to pick the most relevant passages within the retrieved section. Keep conditions and exceptions with the rule they apply to, and carry the original section ID. Use the supplied token counter to fit the result within the limit.

**Check.** Show the input token count before and after trimming. Verify that the assistant can still explain the deadline and exception and cite the correct section.

### 6.3 Keeping Track of an Unfinished Request

Use a supplied response schema to summarize the first excerpt from the rescheduling discussion. Capture the speaker’s reason, their preferred time, the Friday correction, and whether the change is still pending. Update the summary using a second excerpt and pass it to the assistant for the follow-up.

**Check.** Replay a follow-up whose answer depends on the earlier reason or preferred time. Verify that the summary carries those details and represents the change as pending.

### 6.4 Answering with Up-to-Date Information

When a speaker corrects Thursday to Friday, save the selected rehearsal ID in the supplied conversation record. Then change Friday’s booking time in the fixture. When the speaker asks, “Can I move it?”, use the saved ID to fetch the current booking. Search the course 2 handbook index for “how to move a rehearsal booking” and answer with the new lookup and policy passage.

**Check.** Verify that the lookup targets Friday after the correction falls outside the recent messages. The answer gives the updated time, cites the policy it just retrieved, and describes the requested move as pending.

### 6.5 Asking for Missing Information

Run “Can I move it?” in a new conversation with two possible rehearsals. Add a rule that asks which rehearsal the speaker means before looking up its booking. Run a second case where the rehearsal is known but the handbook search returns no rescheduling policy. Have the assistant explain which part it can answer and which fact it cannot verify.

**Check.** Verify that the first case asks one focused question and skips the booking lookup until the speaker answers. Verify that the second reports the known booking details and leaves the rescheduling rules unconfirmed.

### 6.6 Testing Answers in Long Conversations

Run the starter assistant and the revised assistant on the same cases with the same model and starting fixtures. Include a correction outside the recent messages, a booking that changes between turns, and a request that needs clarification. Rerun one case with a single change disabled to see which technique affected the outcome.

**Check.** Record the lookup target, whether the answer or clarification was correct, whether the policy citation was supported where applicable, and total input tokens including any calls used to summarize. Choose the changes to keep based on the observed failures and the token limit.
