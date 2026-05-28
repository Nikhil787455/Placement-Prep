import base64
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


PUBLIC_TESTS: dict[str, list[dict[str, Any]]] = {
    'two-sum': [
        {'input': {'nums': [2, 7, 11, 15], 'target': 9}, 'expected': [0, 1], 'label': 'nums = [2,7,11,15], target = 9'},
        {'input': {'nums': [3, 2, 4], 'target': 6}, 'expected': [1, 2], 'label': 'nums = [3,2,4], target = 6'}
    ],
    'reverse-string': [
        {'input': {'chars': ['h', 'e', 'l', 'l', 'o']}, 'expected': ['o', 'l', 'l', 'e', 'h'], 'label': "chars = ['h','e','l','l','o']"}
    ],
    'binary-search': [
        {'input': {'nums': [-1, 0, 3, 5, 9, 12], 'target': 9}, 'expected': 4, 'label': 'nums = [-1,0,3,5,9,12], target = 9'}
    ],
    'valid-parentheses': [
        {'input': {'s': '()[]{}'}, 'expected': True, 'label': "s = '()[]{}'"},
        {'input': {'s': '([)]'}, 'expected': False, 'label': "s = '([)]'"}
    ],
    'merge-sorted-arrays': [
        {'input': {'nums1': [1, 2, 3, 0, 0, 0], 'm': 3, 'nums2': [2, 5, 6], 'n': 3}, 'expected': [1, 2, 2, 3, 5, 6], 'label': 'nums1 = [1,2,3,0,0,0], m = 3, nums2 = [2,5,6], n = 3'}
    ],
    'factorial-recursion': [
        {'input': {'n': 5}, 'expected': 120, 'label': 'n = 5'}
    ],
    'subsets': [
        {'input': {'nums': [1, 2, 3]}, 'expected': [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]], 'label': 'nums = [1,2,3]'}
    ],
    'merge-two-sorted-lists': [
        {'input': {'list1': [1, 2, 4], 'list2': [1, 3, 4]}, 'expected': [1, 1, 2, 3, 4, 4], 'label': 'list1 = [1,2,4], list2 = [1,3,4]'}
    ],
    'implement-queue-using-stacks': [
        {'input': {'ops': [['push', 1], ['push', 2], ['pop'], ['peek']]}, 'expected': [1, 2], 'label': 'push(1), push(2), pop(), peek()'}
    ],
    'maximum-depth-of-binary-tree': [
        {'input': {'root': [3, 9, 20, None, None, 15, 7]}, 'expected': 3, 'label': 'root = [3,9,20,null,null,15,7]'}
    ],
    'validate-binary-search-tree': [
        {'input': {'root': [2, 1, 3]}, 'expected': True, 'label': 'root = [2,1,3]'},
        {'input': {'root': [5, 1, 4, None, None, 3, 6]}, 'expected': False, 'label': 'root = [5,1,4,null,null,3,6]'}
    ],
    'kth-largest-element': [
        {'input': {'nums': [3, 2, 1, 5, 6, 4], 'k': 2}, 'expected': 5, 'label': 'nums = [3,2,1,5,6,4], k = 2'}
    ],
    'number-of-islands': [
        {'input': {'grid': [['1', '1', '0'], ['0', '1', '0'], ['1', '0', '1']]}, 'expected': 3, 'label': "grid = [['1','1','0'],['0','1','0'],['1','0','1']]"}
    ],
    'assign-cookies': [
        {'input': {'g': [1, 2, 3], 's': [1, 1]}, 'expected': 1, 'label': 'g = [1,2,3], s = [1,1]'}
    ],
    'climbing-stairs': [
        {'input': {'n': 3}, 'expected': 3, 'label': 'n = 3'}
    ],
    'implement-trie': [
        {'input': {'ops': [['insert', 'apple'], ['search', 'apple'], ['startsWith', 'app']]}, 'expected': [True, True], 'label': "insert('apple'), search('apple'), startsWith('app')"}
    ],
    'contains-duplicate': [
        {'input': {'nums': [1, 2, 3, 1]}, 'expected': True, 'label': 'nums = [1,2,3,1]'}
    ],
    'single-number': [
        {'input': {'nums': [4, 1, 2, 1, 2]}, 'expected': 4, 'label': 'nums = [4,1,2,1,2]'}
    ],
    'longest-substring-without-repeating-characters': [
        {'input': {'s': 'abcabcbb'}, 'expected': 3, 'label': "s = 'abcabcbb'"}
    ],
    'move-zeroes': [
        {'input': {'nums': [0, 1, 0, 3, 12]}, 'expected': [1, 3, 12, 0, 0], 'label': 'nums = [0,1,0,3,12]'}
    ],
    'permutations': [
        {'input': {'nums': [1, 2, 3]}, 'expected': [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]], 'label': 'nums = [1,2,3]'}
    ],
    'fibonacci-number': [
        {'input': {'n': 4}, 'expected': 3, 'label': 'n = 4'}
    ]
}

HIDDEN_TESTS: dict[str, list[dict[str, Any]]] = {
    'two-sum': [
        {'input': {'nums': [3, 3], 'target': 6}, 'expected': [0, 1], 'label': 'nums = [3,3], target = 6'},
        {'input': {'nums': [-1, -2, -3, -4, -5], 'target': -8}, 'expected': [2, 4], 'label': 'nums = [-1,-2,-3,-4,-5], target = -8'}
    ],
    'reverse-string': [
        {'input': {'chars': ['H', 'a', 'n', 'n', 'a', 'h']}, 'expected': ['h', 'a', 'n', 'n', 'a', 'H'], 'label': "chars = ['H','a','n','n','a','h']"}
    ],
    'binary-search': [
        {'input': {'nums': [-1, 0, 3, 5, 9, 12], 'target': 2}, 'expected': -1, 'label': 'nums = [-1,0,3,5,9,12], target = 2'}
    ],
    'valid-parentheses': [
        {'input': {'s': '{[]}'}, 'expected': True, 'label': "s = '{[]}'"}
    ],
    'merge-sorted-arrays': [
        {'input': {'nums1': [1], 'm': 1, 'nums2': [], 'n': 0}, 'expected': [1], 'label': 'nums1 = [1], m = 1, nums2 = [], n = 0'},
        {'input': {'nums1': [0], 'm': 0, 'nums2': [1], 'n': 1}, 'expected': [1], 'label': 'nums1 = [0], m = 0, nums2 = [1], n = 1'}
    ],
    'factorial-recursion': [
        {'input': {'n': 0}, 'expected': 1, 'label': 'n = 0'}
    ],
    'subsets': [
        {'input': {'nums': [1, 2]}, 'expected': [[], [1], [2], [1, 2]], 'label': 'nums = [1,2]'}
    ],
    'merge-two-sorted-lists': [
        {'input': {'list1': [], 'list2': [0]}, 'expected': [0], 'label': 'list1 = [], list2 = [0]'}
    ],
    'implement-queue-using-stacks': [
        {'input': {'ops': [['push', 1], ['empty'], ['pop'], ['empty']]}, 'expected': [False, 1, True], 'label': 'push(1), empty(), pop(), empty()'}
    ],
    'maximum-depth-of-binary-tree': [
        {'input': {'root': []}, 'expected': 0, 'label': 'root = []'},
        {'input': {'root': [1, None, 2]}, 'expected': 2, 'label': 'root = [1,null,2]'}
    ],
    'validate-binary-search-tree': [
        {'input': {'root': [2, 2, 2]}, 'expected': False, 'label': 'root = [2,2,2]'}
    ],
    'kth-largest-element': [
        {'input': {'nums': [3, 2, 3, 1, 2, 4, 5, 5, 6], 'k': 4}, 'expected': 4, 'label': 'nums = [3,2,3,1,2,4,5,5,6], k = 4'}
    ],
    'number-of-islands': [
        {'input': {'grid': [['1', '1', '1'], ['0', '1', '0'], ['1', '1', '1']]}, 'expected': 1, 'label': "grid = [['1','1','1'],['0','1','0'],['1','1','1']]"}
    ],
    'assign-cookies': [
        {'input': {'g': [1, 2], 's': [1, 2, 3]}, 'expected': 2, 'label': 'g = [1,2], s = [1,2,3]'}
    ],
    'climbing-stairs': [
        {'input': {'n': 5}, 'expected': 8, 'label': 'n = 5'}
    ],
    'implement-trie': [
        {'input': {'ops': [['insert', 'apple'], ['search', 'app'], ['startsWith', 'app'], ['insert', 'app'], ['search', 'app']]}, 'expected': [False, True, True], 'label': "insert('apple'), search('app'), startsWith('app'), insert('app'), search('app')"}
    ],
    'contains-duplicate': [
        {'input': {'nums': [1, 2, 3, 4]}, 'expected': False, 'label': 'nums = [1,2,3,4]'}
    ],
    'single-number': [
        {'input': {'nums': [2, 2, 1]}, 'expected': 1, 'label': 'nums = [2,2,1]'}
    ],
    'longest-substring-without-repeating-characters': [
        {'input': {'s': 'bbbbb'}, 'expected': 1, 'label': "s = 'bbbbb'"},
        {'input': {'s': 'pwwkew'}, 'expected': 3, 'label': "s = 'pwwkew'"}
    ],
    'move-zeroes': [
        {'input': {'nums': [0]}, 'expected': [0], 'label': 'nums = [0]'}
    ],
    'permutations': [
        {'input': {'nums': [0, 1]}, 'expected': [[0, 1], [1, 0]], 'label': 'nums = [0,1]'}
    ],
    'fibonacci-number': [
        {'input': {'n': 0}, 'expected': 0, 'label': 'n = 0'},
        {'input': {'n': 7}, 'expected': 13, 'label': 'n = 7'}
    ]
}


def run_dsa_code(slug: str, code: str, submit: bool = False) -> dict[str, Any]:
    tests = list(PUBLIC_TESTS.get(slug, []))
    if submit:
        tests.extend(HIDDEN_TESTS.get(slug, []))
    if not tests:
        return {
            'success': False,
            'mode': 'submit' if submit else 'run',
            'passed': 0,
            'total': 0,
            'output': 'No test cases are configured for this problem yet.',
            'tests': []
        }

    with tempfile.TemporaryDirectory() as tmpdir:
        script_path = Path(tmpdir) / 'dsa_runner.py'
        script_path.write_text(build_runner_script(slug, code, tests), encoding='utf-8')
        try:
            process = subprocess.run(
                [sys.executable, str(script_path)],
                capture_output=True,
                text=True,
                timeout=10
            )
        except subprocess.TimeoutExpired:
            return {
                'success': False,
                'mode': 'submit' if submit else 'run',
                'passed': 0,
                'total': len(tests),
                'output': 'Time limit exceeded. Check for infinite loops or very slow logic.',
                'tests': []
            }

    if process.returncode != 0:
        return {
            'success': False,
            'mode': 'submit' if submit else 'run',
            'passed': 0,
            'total': len(tests),
            'output': process.stderr.strip() or process.stdout.strip() or 'Execution failed.',
            'tests': []
        }

    try:
        result = json.loads(process.stdout)
    except json.JSONDecodeError:
        return {
            'success': False,
            'mode': 'submit' if submit else 'run',
            'passed': 0,
            'total': len(tests),
            'output': process.stdout.strip() or 'The runner could not read the program result.',
            'tests': []
        }

    passed = sum(1 for test in result['tests'] if test.get('passed'))
    total = len(result['tests'])
    success = total > 0 and passed == total
    mode = 'submit' if submit else 'run'
    verdict = 'Accepted' if success and submit else 'All visible tests passed' if success else 'Some test cases failed'
    return {
        'success': success,
        'mode': mode,
        'passed': passed,
        'total': total,
        'output': f'{verdict}: {passed}/{total} test cases passed.',
        'user_output': result.get('user_output', ''),
        'tests': result['tests']
    }


def build_runner_script(slug: str, code: str, tests: list[dict[str, Any]]) -> str:
    encoded_code = base64.b64encode(code.encode('utf-8')).decode('ascii')
    tests_json = json.dumps(tests)
    slug_json = json.dumps(slug)
    return f"""
import base64
import contextlib
import copy
import io
import json
import sys
from typing import *

SLUG = {slug_json}
TESTS = json.loads({tests_json!r})
USER_CODE = base64.b64decode({encoded_code!r}).decode('utf-8')


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build_list(values):
    dummy = ListNode()
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def list_to_array(node):
    values = []
    seen = 0
    while node and seen < 1000:
        values.append(node.val)
        node = node.next
        seen += 1
    return values


def build_tree(values):
    if not values:
        return None
    nodes = [None if value is None else TreeNode(value) for value in values]
    child_index = 1
    for node in nodes:
        if node is None:
            continue
        if child_index < len(nodes):
            node.left = nodes[child_index]
            child_index += 1
        if child_index < len(nodes):
            node.right = nodes[child_index]
            child_index += 1
    return nodes[0]


def required(namespace, name):
    value = namespace.get(name)
    if value is None:
        raise NameError(f"Expected a function or class named {{name}}.")
    return value


def run_operations(instance, ops, ignored):
    output = []
    for raw in ops:
        name, *args = raw
        result = getattr(instance, name)(*args)
        if name not in ignored:
            output.append(result)
    return output


def call_solution(namespace, slug, data):
    data = copy.deepcopy(data)
    if slug == 'two-sum':
        return required(namespace, 'twoSum')(data['nums'], data['target'])
    if slug == 'reverse-string':
        chars = data['chars']
        result = required(namespace, 'reverseString')(chars)
        return chars if result is None else result
    if slug == 'binary-search':
        return required(namespace, 'search')(data['nums'], data['target'])
    if slug == 'valid-parentheses':
        return required(namespace, 'isValid')(data['s'])
    if slug == 'merge-sorted-arrays':
        nums1 = data['nums1']
        result = required(namespace, 'merge')(nums1, data['m'], data['nums2'], data['n'])
        return nums1 if result is None else result
    if slug == 'factorial-recursion':
        return required(namespace, 'factorial')(data['n'])
    if slug == 'subsets':
        return required(namespace, 'subsets')(data['nums'])
    if slug == 'merge-two-sorted-lists':
        result = required(namespace, 'mergeTwoLists')(build_list(data['list1']), build_list(data['list2']))
        return list_to_array(result)
    if slug == 'implement-queue-using-stacks':
        queue = required(namespace, 'MyQueue')()
        return run_operations(queue, data['ops'], ignored={{'push'}})
    if slug == 'maximum-depth-of-binary-tree':
        return required(namespace, 'maxDepth')(build_tree(data['root']))
    if slug == 'validate-binary-search-tree':
        return required(namespace, 'isValidBST')(build_tree(data['root']))
    if slug == 'kth-largest-element':
        return required(namespace, 'findKthLargest')(data['nums'], data['k'])
    if slug == 'number-of-islands':
        return required(namespace, 'numIslands')(data['grid'])
    if slug == 'assign-cookies':
        return required(namespace, 'findContentChildren')(data['g'], data['s'])
    if slug == 'climbing-stairs':
        return required(namespace, 'climbStairs')(data['n'])
    if slug == 'implement-trie':
        trie = required(namespace, 'Trie')()
        return run_operations(trie, data['ops'], ignored={{'insert'}})
    if slug == 'contains-duplicate':
        return required(namespace, 'containsDuplicate')(data['nums'])
    if slug == 'single-number':
        return required(namespace, 'singleNumber')(data['nums'])
    if slug == 'longest-substring-without-repeating-characters':
        return required(namespace, 'lengthOfLongestSubstring')(data['s'])
    if slug == 'move-zeroes':
        nums = data['nums']
        result = required(namespace, 'moveZeroes')(nums)
        return nums if result is None else result
    if slug == 'permutations':
        return required(namespace, 'permute')(data['nums'])
    if slug == 'fibonacci-number':
        return required(namespace, 'fib')(data['n'])
    raise ValueError(f'Unsupported problem slug: {{slug}}')


def normalize(slug, value):
    if slug == 'two-sum' and isinstance(value, list):
        return sorted(value)
    if slug in {{'subsets', 'permutations'}} and isinstance(value, list):
        return sorted([list(item) for item in value])
    return value


def to_jsonable(value):
    try:
        json.dumps(value)
        return value
    except TypeError:
        return repr(value)


namespace = {{
    'List': List,
    'Optional': Optional,
    'ListNode': ListNode,
    'TreeNode': TreeNode,
}}
logs = io.StringIO()
results = []

try:
    with contextlib.redirect_stdout(logs):
        exec(USER_CODE, namespace)
except Exception as exc:
    print(json.dumps({{
        'user_output': logs.getvalue(),
        'tests': [{{
            'name': 'Load solution',
            'input': '',
            'expected': '',
            'actual': '',
            'passed': False,
            'error': f'Could not load your code: {{type(exc).__name__}}: {{exc}}'
        }}]
    }}))
    sys.exit(0)

for index, case in enumerate(TESTS, start=1):
    try:
        with contextlib.redirect_stdout(logs):
            actual = call_solution(namespace, SLUG, case['input'])
        expected = case['expected']
        passed = normalize(SLUG, actual) == normalize(SLUG, expected)
        results.append({{
            'name': f'Test {{index}}',
            'input': case.get('label', repr(case['input'])),
            'expected': to_jsonable(expected),
            'actual': to_jsonable(actual),
            'passed': passed,
            'error': None
        }})
    except Exception as exc:
        results.append({{
            'name': f'Test {{index}}',
            'input': case.get('label', repr(case['input'])),
            'expected': to_jsonable(case['expected']),
            'actual': '',
            'passed': False,
            'error': f'{{type(exc).__name__}}: {{exc}}'
        }})

print(json.dumps({{'user_output': logs.getvalue(), 'tests': results}}))
""".strip()
