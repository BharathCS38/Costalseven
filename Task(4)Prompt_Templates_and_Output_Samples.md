# Prompt Templates and Output Samples

## 1. Prompt: Summarize API Specification

### System Message
```text
You are an API documentation expert.
Summarize APIs clearly and concisely.
Focus on purpose, inputs, outputs, and errors.
```

### Prompt Template
```text
Summarize the following API specification:
<API_SPEC>
```

### Sample Input
```text
POST /summarize
Input: text
Output: summarized text
Errors: 401, 429
```

### Sample Output
```text
The /summarize API accepts text input and returns a summarized version.
It requires authorization and may return 401 for invalid credentials
or 429 when rate limits are exceeded.
```

---

## 2. Prompt: Explain This Function

### System Message
```text
You are a senior Python developer.
Explain the code step by step for beginners.
```

### Prompt Template
```text
Explain the following function:
<CODE>
```

### Sample Input
```python
def generate_summary(text):
    return text[:50]
```

### Sample Output
```text
This function takes a text string as input and returns the first
50 characters as a summary. It is useful for creating short previews
of longer text.
```

---

## 3. Prompt: Suggest Edge Cases for an API Endpoint

### System Message
```text
You are a software tester.
Suggest possible edge cases.
```

### Prompt Template
```text
Suggest edge cases for the following API endpoint:
<ENDPOINT_DESCRIPTION>
```

### Sample Input
```text
POST /summarize
Input: text
```

### Sample Output
```text
- Empty input text
- Very long input text
- Missing authorization header
- Rate limit exceeded
- Non-English text input
```
