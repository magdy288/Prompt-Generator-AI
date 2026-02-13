from loguru import logger
import requests
from collections import deque

BASE_URL = "http://localhost:8000"


def try_health():
    r = requests.get(f"{BASE_URL}/health")
    assert r.status_code == 200
    logger.info(f'Health: {r.json()}')

def try_sessions():
    r = requests.get(f"{BASE_URL}/sessions")
    assert r.status_code == 200
    logger.info(f'Sessions List: {r.json()}')


class Chat:
    def __init__(self):
        self.old_session = None

    def new_chat(self, requirements):
        payload = {
            'message': requirements,
            'new_session': True
        }
        response = requests.post(f'{BASE_URL}/chat', json=payload)
        response.raise_for_status()

        data = response.json()
        answer = data['answer']
        
        self.old_session = data['session_id']
        
        return answer
    
    def same_chat(self, requirements: str):
        payload = {
            'message': requirements,
            'new_session': False,
            'session_id': self.old_session
        }

        response = requests.post(f'{BASE_URL}/chat', json=payload)
        response.raise_for_status()

        data = response.json()
        answer = data['answer']
        
        session_history = deque()
        for h in data.get("history", []):
            session_history.append(h)
            
        return answer, session_history
        

# if __name__ == "__main__":
#     chat = Chat()
#     new_chat = chat.new_chat('create agent for betting sport')
#     try_sessions()
#     try_health()
#     print(new_chat)
    
#     old_session_chat, history = chat.same_chat('make the purpose is boxing')
#     try_sessions()
#     try_health()
#     print(old_session_chat)
#     user_history = history[0]
#     ai_generator = history[1]
#     print(user_history)
#     print(ai_generator)
    
    