import requests

response = requests.get('https://opentdb.com/api.php?amount=5&type=boolean')
data = response.json()
results = data['results']

score = 0

for result in results:
    print(result['question'])
    answer = input("Answer (True/False): ")
    if answer == result['correct_answer']:
        score += 1


print(f"SCORE {score}/5")
