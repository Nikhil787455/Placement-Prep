import json
from pathlib import Path
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.schemas.dsa import DSAQuestionResponse
from app.services.dsa_runner import run_dsa_code

router = APIRouter(prefix='/dsa', tags=['dsa'])
DATA_FILE = Path(__file__).resolve().parents[1] / 'seed' / 'dsa_questions.json'


class DSACodeRequest(BaseModel):
    code: str

TOPIC_VIDEOS = {
    'Arrays': [
        {
            'title': 'Two Sum - NeetCode solution',
            'url': 'https://neetcode.io/solutions/two-sum',
            'source': 'NeetCode'
        },
        {
            'title': 'Merge Sorted Arrays - take U forward',
            'url': 'https://www.youtube.com/watch?v=n7uwj04E0I4',
            'source': 'take U forward'
        }
    ],
    'Strings': [
        {
            'title': 'Reverse String - NeetCode solution',
            'url': 'https://neetcode.io/solutions/reverse-string',
            'source': 'NeetCode'
        }
    ],
    'Binary Search': [
        {
            'title': 'Binary Search - take U forward guide',
            'url': 'https://takeuforward.org/blogs/binary-search',
            'source': 'take U forward'
        },
        {
            'title': 'Binary Search - NeetCode solution',
            'url': 'https://neetcode.io/solutions/binary-search',
            'source': 'NeetCode'
        }
    ],
    'Stack': [
        {
            'title': 'Valid Parentheses - NeetCode solution',
            'url': 'https://neetcode.io/solutions/valid-parentheses',
            'source': 'NeetCode'
        }
    ],
    'DP': [
        {
            'title': 'Climbing Stairs - NeetCode solution',
            'url': 'https://neetcode.io/solutions/climbing-stairs',
            'source': 'NeetCode'
        }
    ],
    'Trees': [
        {
            'title': 'Binary Tree Traversal - take U forward',
            'url': 'https://takeuforward.org/data-structure/inorder-traversal-of-binary-tree/',
            'source': 'take U forward'
        }
    ],
    'Linked List': [
        {
            'title': 'Merge Two Sorted Lists - NeetCode solution',
            'url': 'https://neetcode.io/solutions/merge-two-sorted-lists',
            'source': 'NeetCode'
        }
    ],
    'Recursion': [
        {
            'title': 'Recursion in Data Structures - freeCodeCamp',
            'url': 'https://www.youtube.com/watch?v=IJDJ0kBx2LM',
            'source': 'freeCodeCamp'
        }
    ],
    'Backtracking': [
        {
            'title': 'Backtracking Algorithms - freeCodeCamp',
            'url': 'https://www.youtube.com/watch?v=A80YzvNwqXA',
            'source': 'freeCodeCamp'
        }
    ],
    'Queue': [
        {
            'title': 'Queue Data Structure - GeeksforGeeks',
            'url': 'https://www.geeksforgeeks.org/queue-data-structure/',
            'source': 'GeeksforGeeks'
        }
    ],
    'BST': [
        {
            'title': 'Validate Binary Search Tree - NeetCode solution',
            'url': 'https://neetcode.io/solutions/validate-binary-search-tree',
            'source': 'NeetCode'
        }
    ],
    'Heap': [
        {
            'title': 'Kth Largest Element - NeetCode solution',
            'url': 'https://neetcode.io/solutions/kth-largest-element-in-an-array',
            'source': 'NeetCode'
        }
    ],
    'Graph': [
        {
            'title': 'Number of Islands - NeetCode solution',
            'url': 'https://neetcode.io/solutions/number-of-islands',
            'source': 'NeetCode'
        }
    ],
    'Greedy': [
        {
            'title': 'Greedy Algorithms - freeCodeCamp',
            'url': 'https://www.youtube.com/watch?v=bC7o8P_Ste4',
            'source': 'freeCodeCamp'
        }
    ],
    'Trie': [
        {
            'title': 'Implement Trie - NeetCode solution',
            'url': 'https://neetcode.io/solutions/implement-trie-prefix-tree',
            'source': 'NeetCode'
        }
    ],
    'Hashing': [
        {
            'title': 'Contains Duplicate - NeetCode solution',
            'url': 'https://neetcode.io/solutions/contains-duplicate',
            'source': 'NeetCode'
        }
    ],
    'Bit Manipulation': [
        {
            'title': 'Single Number - NeetCode solution',
            'url': 'https://neetcode.io/solutions/single-number',
            'source': 'NeetCode'
        }
    ],
    'Sliding Window': [
        {
            'title': 'Longest Substring Without Repeating Characters - NeetCode solution',
            'url': 'https://neetcode.io/solutions/longest-substring-without-repeating-characters',
            'source': 'NeetCode'
        }
    ],
    'Two Pointers': [
        {
            'title': 'Move Zeroes - take U forward',
            'url': 'https://takeuforward.org/data-structure/move-all-zeroes-to-the-end-of-the-array/',
            'source': 'take U forward'
        }
    ]
}

SLUG_VIDEOS = {
    'two-sum': TOPIC_VIDEOS['Arrays'][:1],
    'merge-sorted-arrays': TOPIC_VIDEOS['Arrays'][1:],
    'reverse-string': TOPIC_VIDEOS['Strings'],
    'binary-search': TOPIC_VIDEOS['Binary Search'],
    'valid-parentheses': TOPIC_VIDEOS['Stack'],
    'merge-two-sorted-lists': TOPIC_VIDEOS['Linked List'],
    'validate-binary-search-tree': TOPIC_VIDEOS['BST'],
    'kth-largest-element': TOPIC_VIDEOS['Heap'],
    'number-of-islands': TOPIC_VIDEOS['Graph'],
    'climbing-stairs': TOPIC_VIDEOS['DP'],
    'implement-trie': TOPIC_VIDEOS['Trie'],
    'contains-duplicate': TOPIC_VIDEOS['Hashing'],
    'single-number': TOPIC_VIDEOS['Bit Manipulation'],
    'longest-substring-without-repeating-characters': TOPIC_VIDEOS['Sliding Window'],
}


def _load_questions() -> list[dict]:
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as fd:
        data = json.load(fd)
    return [_with_video_links(item) for item in data]


def _with_video_links(question: dict) -> dict:
    videos = SLUG_VIDEOS.get(question.get('slug'), TOPIC_VIDEOS.get(question.get('topic'), []))
    return {**question, 'video_links': videos}

@router.get('/', response_model=list[DSAQuestionResponse])
def list_questions():
    return _load_questions()

@router.get('/{slug}', response_model=DSAQuestionResponse)
def get_question(slug: str):
    data = _load_questions()
    item = next((q for q in data if q['slug'] == slug), None)
    if not item:
        raise HTTPException(status_code=404, detail='Question not found')
    return item


@router.post('/{slug}/run', response_model=dict)
def run_question_code(slug: str, request: DSACodeRequest):
    ensure_question_exists(slug)
    return run_dsa_code(slug, request.code, submit=False)


@router.post('/{slug}/submit', response_model=dict)
def submit_question_code(slug: str, request: DSACodeRequest):
    ensure_question_exists(slug)
    return run_dsa_code(slug, request.code, submit=True)


def ensure_question_exists(slug: str) -> None:
    if not any(q['slug'] == slug for q in _load_questions()):
        raise HTTPException(status_code=404, detail='Question not found')
