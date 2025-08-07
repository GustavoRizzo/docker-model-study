from urllib.request import Request, urlopen
from urllib.error import URLError
import json


def sample_example():
    """
    This function demonstrates how to make a POST request to a local server
    running a model engine, specifically for the Gemma model.
    """
    url = 'http://localhost:12434/engines/llama.cpp/v1/chat/completions'
    data = {
        'model': 'ai/gemma3n',
        'messages': [
            {'role': 'system', 'content': 'You are a helpful assistant.'},
            {'role': 'user', 'content': 'Please write 20 words about the fall of Rome.'}
        ]
    }

    try:
        req = Request(
            url=url,
            data=json.dumps(data).encode('utf-8'),
            headers={'Content-Type': 'application/json'},
            method='POST'
        )
        with urlopen(req) as response:
            print(response.read().decode('utf-8'))
    except URLError as e:
        print(f'Error: {e.reason}')