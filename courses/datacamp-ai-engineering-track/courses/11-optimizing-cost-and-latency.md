# 11. Optimizing Cost and Latency for AI Applications

Part of the [DataCamp AI Engineering track plan](../README.md). Stage: 3. Application quality. 6 lessons, 2-3 hours. Each lesson is designed for approximately 20-25 minutes.

## Summary

Learners use traces to find slow and expensive steps in the speaker assistant. They test prompt caching and model routing, then decide which changes meet the same quality requirements at a lower cost or latency.

## Learning objectives

- Attribute latency and token cost to individual steps and end-to-end requests
- Compare cache behavior using repeated requests and recorded cached-token counts
- Route routine questions to a smaller model and send harder cases to the baseline model
- Compare answer and citation quality, cost per successful request, and median and tail latency
- Make a release decision using a paired evaluation and predeclared thresholds

## Why here

Learners use traces from course 9 and the held-out cases and scoring rules from course 10 to compare cost and latency changes against the same quality requirements.

## Transformation

From "I can find a cheaper model" to "I can show which changes improve cost or latency while meeting the application's quality requirements."

## Theory or application

Theory and application

## Build details

### Syntax / functionality involved

Trace spans, token usage and cached-token fields, a supplied price table, elapsed time, stable prompt prefixes, a model router, request-level retries, and paired comparisons by case ID.

### How it's used in the exercises

Supply baseline traces, recorded cache hits and misses, and the versioned evaluation set from course 10. Include simple policy lookups, ambiguous requests, cases with insufficient evidence, and requests with expected local draft actions. Use development cases to set the cache warm-up procedure, tune routing, and rehearse the comparison. In the final exercise, run the baseline, prompt caching alone, and model routing alone on the same held-out cases. Use the same handbook, tools, response contract, scoring rules, and request order across variants. Reset the draft store for each case.

### Model / release

Python 3.13. Reuse the model client and trace exports from course 9. Use DataCamp-funded baseline and smaller models that are available in the exercise environment. Supply dated prices and recorded measurements so grading works without live billing or a cache hit on demand.

### Source material

- DataCamp's V2 outline proposes trace analysis, prompt caching, smaller-model routing, and evaluation reruns.
- [Observability](09-done-monitoring-and-observability-for-llm-applications.md) and [evaluation](10-done-evaluating-rag-and-agents.md) supply the trace spans, scoring rules, and comparison cases.

## Lesson outline and source map

| Lesson | Title | Source |
| :---- | :---- | :---- |
| 11.1 | Finding Expensive and Slow Steps | Course 9 traces and token costs |
| 11.2 | Measuring Cost and Latency per Request | Course 10 version comparisons and recorded traces |
| 11.3 | Measuring Prompt Caching | DataCamp V2 caching exercise |
| 11.4 | Routing Requests by Difficulty | DataCamp V2 routing exercise |
| 11.5 | Preparing a Fair Comparison | Course 10 development cases and scoring rules |
| 11.6 | Comparing Caching and Routing | Course 10 held-out evaluation and course 13 release gates |

## Detailed lesson outline

### 11.1 Finding Expensive and Slow Steps

Inspect traces for a routine rehearsal lookup and a question that triggers several search calls. Attribute elapsed time and token cost to model and tool steps. Compare end-to-end timing with the span timings.

**Check.** Identify the largest cost contributor and the slowest step for each case. Explain why adding the duration of parallel spans can overstate elapsed time.

### 11.2 Measuring Cost and Latency per Request

Group traces by request ID so retries count toward the original request. Count a request as successful when its outcome passes the case rubric. This includes a correct clarification or a correct statement that the handbook has insufficient evidence. Divide the total spend across all attempts by the number of successful requests. Report the number attempted, succeeded, and failed, plus median and 95th-percentile end-to-end latency over all attempted requests.

**Check.** Include a retried success and a failed request in spending. Use the success count as the denominator and report an undefined cost per success if none succeeded.

### 11.3 Measuring Prompt Caching

Keep the common instructions and output schema at the start of the request. Put the user question and retrieved handbook sections after that shared prefix. Compare repeated requests before and after the change using recorded token and latency measurements.

**Check.** Identify a hit and a miss from the recorded cached-token counts. Estimate the cost difference with the supplied price table and confirm the answer checks still pass.

### 11.4 Routing Requests by Difficulty

Use development cases to define a routing rule. Send straightforward handbook lookups to the smaller model and keep the baseline model for ambiguous or multi-part questions. Record the route and include any additional model calls or retries in its cost.

**Check.** Show the route for a straightforward lookup and for a question that combines two handbook policies. Inspect an incorrect route and revise the rule using the development cases.

### 11.5 Preparing a Fair Comparison

Use the development cases to dry-run a paired report. Set the minimum pass rate using the course 10 scoring rules for answers, citations, and tool outcomes. Fix the router, request order, and cache warm-up procedure before opening the held-out set. Keep the baseline model for the caching variant and the baseline prompt layout for the routing variant. Warm the shared prefix with development requests and record cached-token counts for every variant.

**Check.** Join results by case ID, account for a missing or failed run, and verify that each variant uses the same handbook, response contract, and starting tool state.

### 11.6 Comparing Caching and Routing

Run the baseline, prompt caching alone, and model routing alone on the same held-out cases. Compare answer and citation quality, correct tool outcomes, median and 95th-percentile end-to-end latency, and cost per successful request. Include routing, fallback, retry, and failed-request costs. Report cache hits and misses so readers can see which measurements reflect a warm prefix. Apply the predeclared thresholds and choose which variant to release, including the baseline if it performs best against the criteria.

**Check.** Submit one paired results table and a release decision that names one held-out case behind the trade-off and a threshold to carry into [CI/CD](13-done-ci-cd-for-ai-applications.md).
