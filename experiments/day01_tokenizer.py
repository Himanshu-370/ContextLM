import re

text = "The API returns HTTP 429 after 100 requests."
budget = 5

words = text.split()
pieces = re.findall(r"\w+|[^\w\s]", text)

# Assign an ID the first time each piece appears.
vocabulary = {piece: index for index, piece in enumerate(dict.fromkeys(pieces))}
token_ids = [vocabulary[piece] for piece in pieces]

print(f"Words ({len(words)}): {words}")
print(f"Tokens ({len(pieces)}): {pieces}")
print(f"Token IDs: {token_ids}")
print(f"First {budget} tokens: {pieces[:budget]}")
