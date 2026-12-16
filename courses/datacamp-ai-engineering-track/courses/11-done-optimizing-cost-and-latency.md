# 11. Cost and Latency Optimization - DONE

Part of the [DataCamp AI Engineering track plan](../README.md). Stage: 3. Application quality. 7 lessons, 2-3 hours. Each lesson is designed for approximately 20-25 minutes.

## Summary

Learners reduce the API cost of running the speaker assistant while keeping answers correct and response times acceptable. They shorten outputs, reuse prompts and answers, and route questions to models that can handle them at lower cost. They use batch processing for work that can wait, then improve how quickly an interactive request starts and finishes.

## Learning objectives

- Calculate cost per successful request and compare it with answer quality and p95 response time
- Reduce output tokens while retaining the details and citations the answer needs
- Measure prompt cache hits and reuse complete answers for exact repeat requests
- Route routine requests to a lower-cost model and count any additional calls
- Compare standard API calls with an asynchronous batch using cost per valid result and total turnaround
- Measure time to first visible text and time to the complete answer when using streaming and parallel calls
- Use deadlines, timeouts, and fallbacks to handle slow API requests

## Why here

[Monitoring](09-done-monitoring-and-observability-for-llm-applications.md) supplies the traces and token counts. [Evaluation](10-done-evaluating-rag-and-agents.md) supplies the cases and scoring rules. Learners now change the application and compare what each change does to cost, response time, and answer quality.

## Transformation

From “I can see what my API calls cost” to “I can lower the cost per successful request and show that the assistant still answers correctly within its response-time target.”

## Theory or application

Theory and application

## Build details

### Syntax / functionality involved

Model usage and pricing, compact outputs, cached-input token counts, response cache keys, model routing, JSONL batch requests and result IDs, stream timing, parallel API calls, timeouts, and fallbacks.

### How it's used in the exercises

Use the existing speaker assistant, trace exports from course 9, and the evaluation cases from course 10. Supply model prices and recorded usage and timing for each change. For batch processing, supply 100 fictional speaker bios, a classification schema, and completed batch and Flex examples. For latency, supply two independent lookups with known delays and a set of requests with occasional slow provider calls. In the final exercise, compare the baseline, prompt caching alone, and model routing alone on the same held-out questions.

### Model / release

Python 3.13. Reuse the model wrapper and Pydantic dependency from the earlier courses. Use DataCamp-funded hosted models for live calls. Supply dated prices and recorded results for cache hits, completed batch jobs, Flex requests, and late responses. OpenAI is winding down the Flex beta, so the Flex part uses a recorded run.

### Source material

- [Observability](09-done-monitoring-and-observability-for-llm-applications.md) supplies request timings and token usage. [Evaluation](10-done-evaluating-rag-and-agents.md) supplies held-out cases and scoring rules.
- [Microsoft’s caching lesson](https://learn.microsoft.com/en-us/training/modules/aaai-optimize-multi-agent-performance-cost-azure/3-implement-multi-level-cache-strategies) and the [OpenAI prompt caching guide](https://developers.openai.com/api/docs/guides/prompt-caching) cover the two forms of caching used in the exercises.
- [AWS’s model routing exercise](https://builder.aws.com/content/3MUzZIbYAuvk2QyIfg7Ka88fiUz/route-easy-questions-to-a-cheaper-model-a-cost-aware-llm-router-on-amazon-bedrock) compares a baseline, prompt caching, and model routing on the same questions.
- [OpenAI’s Batch API](https://developers.openai.com/api/docs/guides/batch) and [Flex processing](https://developers.openai.com/api/docs/guides/flex-processing) guides supply the offline processing examples.
- [Anthropic’s latency lab](https://platform.claude.com/cookbook/latency-optimization-latency-optimization) supplies examples of shorter outputs, streaming, parallel work, and deadlines.

## Lesson outline and source map

| Lesson | Title | Source |
| :---- | :---- | :---- |
| 11.1 | Introduction to Cost and Latency Optimization | Courses 9 and 10 traces, usage, and answer checks |
| 11.2 | Reducing Output Tokens | Course 1 tokens and model costs and Anthropic latency lab |
| 11.3 | Prompt Caching and Response Caching | OpenAI prompt caching guide and Microsoft caching lesson |
| 11.4 | Model Routing | AWS model routing exercise and course 10 quality checks |
| 11.5 | Batch APIs for Offline Work | OpenAI Batch API and recorded Flex processing example |
| 11.6 | Streaming and Parallel Calls | Course 1 streaming, course 7 parallel work, and Anthropic latency lab |
| 11.7 | Handling Slow API Requests | Anthropic latency lab and recorded slow requests |

## Detailed lesson outline

### 11.1 Introduction to Cost and Latency Optimization

Start with a trace that shows the same handbook prefix being sent repeatedly. Give learners fictional results for 100 requests per version. The original costs $1.20 and answers 95 correctly. Prompt caching costs $0.90 and also answers 95 correctly. The smaller model costs $0.70 and answers 88 correctly. Supply p95 response times of 4.0, 3.2, and 2.8 seconds and a quality floor of 95 correct answers.

**Check.** Divide total spend by successful requests, including the cost of retries and failures in total spend. Use the quality floor to choose a version and explain the choice from the cost and latency results.

### 11.2 Reducing Output Tokens

Run one handbook question with the same model and retrieved evidence. Compare a verbose answer with a concise answer that contains the deadline, any applicable exception, and a citation. Inspect the returned token counts and completion status.

**Check.** Show the change in output tokens, estimated cost, and elapsed time. Verify that the shorter answer includes the required facts and citation and completes within its output limit.

### 11.3 Prompt Caching and Response Caching

Keep common instructions and reference material at the start of the prompt. Put each speaker's question and any question-specific evidence at the end. Use recorded cache usage and dated prices to compare the cost of a cold and a warm request. Then implement an exact response cache for a public handbook question using the question, model and prompt settings, and handbook version as the key.

**Check.** Use cached-input tokens to identify what the provider reused. Repeat the exact question and check that the cached answer requires zero model calls. Change the handbook version and check that the app generates a fresh answer.

### 11.4 Model Routing

Use course 10 development cases to route routine policy lookups to a lower-cost model and multi-part questions to the stronger model. Run an example in which the first answer fails a supplied output check and the stronger model answers it on a second call.

**Check.** Identify a correct route and a misroute. Count the cost of the routing decision if it makes an API call, plus both answer attempts in the fallback case.

### 11.5 Batch APIs for Offline Work

Classify 100 fictional speaker bios using the same model and schema. Compare individual standard calls with a Batch API job. Prepare a JSONL request file and join completed responses to the bios by request ID. Use a recorded Flex run to see how individual discounted requests behave when capacity is limited and a request falls back to Standard.

**Check.** Compare cost per valid classification and time until all results are ready. Account for failed records and any retry spend. Explain which processing option fits a job that can finish overnight.

### 11.6 Streaming and Parallel Calls

Run an interactive request that needs both a booking lookup and a handbook search. In the supplied example those reads take 0.8 and 1.2 seconds. Compare sequential and parallel lookups with the same model and evidence. Then use the streaming code from course 1 to show the answer as text arrives.

**Check.** Compare the wait for the lookups before and after parallelizing them. Record time to first visible text and time until the complete answer. Verify that the answer and citation remain correct and that the number of billed model calls stays the same.

### 11.7 Handling Slow API Requests

Replay requests under a three-second response deadline with a fixture that sometimes delays the primary API call. Set a timeout on that call and use a fallback only if enough time remains. Apply the fallback before showing answer text so the user gets one coherent response.

**Check.** Compare p95 across attempted requests, the number of correct answers delivered on time, and the total cost of all attempts. Count an unanswered timeout as a failure.

**Final exercise.** Run the original assistant, prompt caching alone, and model routing alone on the same held-out cases from course 10. Keep the handbook, tools, request order, and scoring rules fixed. Reset the draft store for each case and record which requests hit the prompt cache. Report answer quality, p95 end-to-end latency, and cost per successful request, including router, retry, and fallback spend. Choose the lowest-cost variant that meets the supplied quality floor and latency target.
