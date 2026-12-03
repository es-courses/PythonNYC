import requests

response = requests.get('https://random-word-api.herokuapp.com/word')
data = response.json()
print(data)
word = data[0]
print(word)