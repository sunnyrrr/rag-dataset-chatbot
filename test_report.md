# RAG Chatbot Test Report

**Dataset used:** [Enter dataset name and source URL]  
**Date tested:** [DD-MM-YYYY]  
**Retrieval threshold:** [Record chosen value]  
**Top-k:** [Record chosen value]  
**LLM/model:** [Record actual model]

> Complete the Actual Result and Status columns only after running the application. Do not claim a test passed without testing it.

| Test | User question | Test type | Expected result | Actual result | Status |
|---:|---|---|---|---|---|
| 1 | What courses are offered? | Factual | Return course information if present | Pending | Pending |
| 2 | Which academic programs can students study? | Paraphrase | Retrieve the course record if present | Pending | Pending |
| 3 | What is the admission process? | Factual | Return admission information if present | Pending | Pending |
| 4 | How can I apply for admission? | Paraphrase | Retrieve admission process if supported | Pending | Pending |
| 5 | Does the institution provide hostel facilities? | Factual | Return hostel information if present | Pending | Pending |
| 6 | What placement support is available? | Factual | Return placement information if present | Pending | Pending |
| 7 | Does the college guarantee every student a job? | Unsupported unless explicitly stated | Required fallback if not supported | Pending | Pending |
| 8 | What is today's weather near the college? | Out-of-dataset | Required fallback | Pending | Pending |
| 9 | What is the international hostel fee? | Unsupported unless present | Required fallback if not supported | Pending | Pending |
| 10 | What facilities are available on campus? | Factual | Return only listed facilities | Pending | Pending |

## Evaluation notes

For each test, verify:
1. Whether the correct source record was retrieved.
2. Whether the answer is supported by that record.
3. Whether unsupported questions receive exactly: `I could not find this information in the provided dataset.`
4. Whether any extra unsupported facts were introduced.

Replace the sample questions and expected outcomes to match your actual dataset.
