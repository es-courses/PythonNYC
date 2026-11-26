
import requests
import html 

response = requests.get('https://opentdb.com/api.php?amount=5&type=boolean')

data = response.json()
results = data['results']

# Initialize score to zero

for item in results:
    question = html.unescape(item['question'])
    print(question)
    # Ask user for the answer (T/F)
    # Check answer, if correct increase score


# Print the score in the form 3/5