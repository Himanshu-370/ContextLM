# Day 1 · Tokenization and context budgets

Run the script from the repo root. Compare the whitespace word count with
the count from the toy tokenizer, which separates punctuation.

```sh
python3 experiments/day01_tokenizer.py
```

1. Predict what survives under a five-token budget, then run the script.
2. Change the text to `Use exponential backoff. The API returns HTTP 429 after 100 requests.`
   and the budget to 10. Predict the final token before running it.
3. For “When does the API return 429?”, find the shortest exact excerpt
   that answers the question. Count its tokens using the same tokenizer.
4. Record the prefix, your excerpt, and what each keeps or drops.

The toy vocabulary is rebuilt for each input. A trained model normally
uses an existing vocabulary with stable token IDs.
