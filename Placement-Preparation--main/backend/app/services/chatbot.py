from pathlib import Path
from typing import Any
import json
import re

KB_DIR = Path(__file__).resolve().parents[1] / 'seed'

STOP_WORDS = {
    'a', 'about', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'can', 'do',
    'does', 'explain', 'for', 'from', 'give', 'how', 'i', 'in', 'is', 'it',
    'me', 'of', 'on', 'or', 'please', 'tell', 'the', 'to', 'what', 'when',
    'where', 'why', 'with'
}

DIRECT_ANSWERS = {
    'time complexity': (
        'Time complexity describes how the running time of an algorithm grows as '
        'the input size grows. It is usually written with Big O notation. For '
        'example, O(1) means constant time, O(log n) often means the input is '
        'halved each step, O(n) means one pass over the input, O(n log n) is '
        'common for efficient sorting, and O(n^2) usually means nested loops over '
        'the same input. In interviews, mention the dominant operation and ignore '
        'constants, so 2n + 5 becomes O(n).'
    ),
    'space complexity': (
        'Space complexity describes how much extra memory an algorithm uses as '
        'the input size grows. Sorting in place may use O(1) extra space, a hash '
        'map storing every element uses O(n), and recursion can use O(h) or O(n) '
        'stack space depending on recursion depth.'
    ),
    'big o': (
        'Big O notation describes growth rate while ignoring constants and smaller '
        'terms. Common orders are O(1), O(log n), O(n), O(n log n), O(n^2), and '
        'O(2^n). It helps compare algorithms as input size becomes large.'
    ),
    'algorithm': (
        'An algorithm is a step-by-step method for solving a problem. A strong '
        'interview explanation covers the idea, correctness intuition, edge cases, '
        'time complexity, and space complexity.'
    ),
    'data structure': (
        'A data structure is a way to organize data so operations like search, '
        'insert, delete, and update are efficient. Arrays, linked lists, stacks, '
        'queues, hash tables, trees, heaps, and graphs are common examples.'
    ),
    'array': (
        'An array stores elements in contiguous indexed positions. It gives O(1) '
        'random access by index, but inserting or deleting in the middle usually '
        'costs O(n) because elements may need to shift.'
    ),
    'linked list': (
        'A linked list stores nodes where each node points to the next node. It '
        'supports O(1) insertion if you already have the position, but searching '
        'by value or index takes O(n).'
    ),
    'stack': (
        'A stack is a LIFO data structure: the last item pushed is the first item '
        'popped. It is useful for parentheses matching, recursion, undo history, '
        'DFS, and expression evaluation.'
    ),
    'queue': (
        'A queue is a FIFO data structure: the first item added is the first item '
        'removed. It is useful for BFS, scheduling, buffering, and producer-consumer '
        'workflows.'
    ),
    'hash table': (
        'A hash table maps keys to values using a hash function. Average lookup, '
        'insert, and delete are O(1), but worst case can become O(n) if many keys '
        'collide. Collisions are handled with chaining or open addressing.'
    ),
    'hash map': (
        'A hash map is a key-value data structure backed by hashing. It is often '
        'used for fast lookup, counting frequencies, detecting duplicates, or '
        'storing complements as in Two Sum.'
    ),
    'tree': (
        'A tree is a hierarchical data structure with nodes and edges. Each child '
        'has one parent except the root. Trees are used for search, indexes, '
        'parsing, file systems, and hierarchy.'
    ),
    'binary search tree': (
        'A binary search tree keeps smaller values in the left subtree and larger '
        'values in the right subtree. Search, insert, and delete are O(h), where h '
        'is tree height. A balanced BST gives O(log n); a skewed BST can become O(n).'
    ),
    'graph': (
        'A graph is a set of vertices connected by edges. Graphs model networks, '
        'routes, dependencies, and relationships. Common traversals are BFS and '
        'DFS, both O(V + E).'
    ),
    'recursion': (
        'Recursion solves a problem by calling the same function on smaller inputs. '
        'Every recursive solution needs a base case to stop and a recursive step '
        'that moves toward that base case.'
    ),
    'dynamic programming': (
        'Dynamic programming solves problems with overlapping subproblems and '
        'optimal substructure by storing previous results. Use memoization for '
        'top-down recursion or tabulation for bottom-up iteration.'
    ),
    'greedy algorithm': (
        'A greedy algorithm makes the best local choice at each step. It works only '
        'when local choices lead to a globally optimal answer, such as activity '
        'selection or assigning cookies after sorting.'
    ),
    'binary search': (
        'Binary search finds a target in a sorted array by comparing the middle '
        'element and discarding half of the search space each step. Keep left and '
        'right pointers, compute mid, then move left or right depending on whether '
        'nums[mid] is smaller or larger than the target. Time: O(log n), Space: O(1).'
    ),
    'sliding window': (
        'Sliding window is a technique for problems on contiguous subarrays or '
        'substrings. Keep left and right boundaries, expand to include new items, '
        'and shrink when the window violates the condition. Many such solutions run '
        'in O(n).'
    ),
    'two pointers': (
        'Two pointers uses two indexes that move through a collection, often from '
        'both ends or at different speeds. It is common for sorted arrays, linked '
        'list cycle detection, reversing, and pair-sum style problems.'
    ),
    'backtracking': (
        'Backtracking explores choices recursively and undoes each choice before '
        'trying the next one. It is used for subsets, permutations, combinations, '
        'N-Queens, and constraint-search problems.'
    ),
    'heap': (
        'A heap is a tree-based priority queue. A min heap gives quick access to '
        'the smallest item and a max heap to the largest. Push and pop are O(log n); '
        'peek is O(1).'
    ),
    'deadlock': (
        'A deadlock happens when processes wait forever because each one holds a '
        'resource another process needs. The four conditions are mutual exclusion, '
        'hold and wait, no preemption, and circular wait. Prevention usually breaks '
        'one of these conditions, such as enforcing lock ordering.'
    ),
    'process': (
        'A process is a running program with its own memory space, resources, and '
        'execution state. Processes are isolated from each other, so communication '
        'usually needs IPC mechanisms like pipes, sockets, or shared memory.'
    ),
    'thread': (
        'A thread is a lightweight execution unit inside a process. Threads in the '
        'same process share memory, which makes communication faster but introduces '
        'risks like race conditions if shared data is not synchronized.'
    ),
    'race condition': (
        'A race condition happens when the output depends on the timing of multiple '
        'threads or processes accessing shared data. Use locks, semaphores, atomic '
        'operations, or immutable data to prevent unsafe interleavings.'
    ),
    'cpu scheduling': (
        'CPU scheduling decides which ready process gets CPU time. Common algorithms '
        'include FCFS, SJF, Round Robin, and Priority Scheduling. Compare them using '
        'waiting time, turnaround time, response time, throughput, and fairness.'
    ),
    'normalization': (
        'Normalization organizes relational tables to reduce duplicate data and '
        'avoid insert, update, and delete anomalies. 1NF removes repeating groups, '
        '2NF removes partial dependency on a composite key, and 3NF removes '
        'transitive dependency.'
    ),
    'primary key': (
        'A primary key uniquely identifies each row in a table. It must be unique '
        'and not null. A table usually has one primary key, which may contain one '
        'column or multiple columns.'
    ),
    'foreign key': (
        'A foreign key is a column or set of columns that refers to a primary key '
        'in another table. It maintains relationships and referential integrity.'
    ),
    'database index': (
        'A database index is an auxiliary structure that speeds up reads by making '
        'lookups faster, often using a B-tree or hash structure. The trade-off is '
        'extra storage and slower writes because the index must also be updated.'
    ),
    'tcp': (
        'TCP is a connection-oriented transport protocol. It provides reliable, '
        'ordered delivery with acknowledgements, retransmission, flow control, and '
        'congestion control. It is used for web, email, SSH, and file transfer.'
    ),
    'udp': (
        'UDP is a connectionless transport protocol. It is faster and simpler than '
        'TCP but does not guarantee delivery, ordering, or retransmission. It is '
        'useful for DNS, streaming, VoIP, and online games.'
    ),
    'http': (
        'HTTP is an application-layer protocol used by web clients and servers. A '
        'client sends requests such as GET or POST, and the server returns responses '
        'with status codes, headers, and usually a body.'
    ),
    'https': (
        'HTTPS is HTTP over TLS. It encrypts traffic, verifies server identity with '
        'certificates, and protects data from tampering or eavesdropping in transit.'
    ),
    'virtual dom': (
        'The Virtual DOM is a lightweight JavaScript representation of the browser '
        'DOM. React updates this representation first, compares it with the previous '
        'version, then applies the smallest practical set of real DOM changes.'
    ),
    'rest api': (
        'A REST API exposes resources through stateless HTTP endpoints. Common '
        'methods are GET for reading, POST for creating, PUT/PATCH for updating, '
        'and DELETE for removing. Good REST APIs use clear resource URLs and HTTP '
        'status codes.'
    ),
    'sql injection': (
        'SQL injection is a security bug where user input is treated as SQL code. '
        'Use parameterized queries or prepared statements, validate input, and avoid '
        'string-building SQL with raw user values.'
    ),
    'oop': (
        'Object-oriented programming organizes code around objects that combine '
        'data and behavior. The main pillars are encapsulation, inheritance, '
        'polymorphism, and abstraction.'
    ),
    'polymorphism': (
        'Polymorphism means the same interface can have different implementations. '
        'Different classes can implement the same method name, and the runtime '
        'object decides which behavior runs.'
    ),
    'encapsulation': (
        'Encapsulation keeps data and methods together and hides internal details '
        'behind a clear public interface. It reduces accidental misuse and makes '
        'code easier to change.'
    ),
    'inheritance': (
        'Inheritance lets one class reuse or extend behavior from another class. It '
        'can reduce duplication, but overusing it can make code tightly coupled.'
    ),
    'abstraction': (
        'Abstraction hides unnecessary implementation details and exposes only what '
        'the user of a component needs. Interfaces, classes, and functions are '
        'common tools for abstraction.'
    )
}

ALIASES = {
    'asymptotic notation': 'big o',
    'auxiliary space': 'space complexity',
    'big o notation': 'big o',
    'big-o': 'big o',
    'bst': 'binary search tree',
    'dbms normalization': 'normalization',
    'dictionary': 'hash map',
    'dict': 'hash map',
    'dp': 'dynamic programming',
    'hashing': 'hash table',
    'hashtable': 'hash table',
    'memory complexity': 'space complexity',
    'object oriented programming': 'oop',
    'oops': 'oop',
    'os scheduling': 'cpu scheduling',
    'rest': 'rest api',
    'restful api': 'rest api'
}

QUESTION_PREFIXES = [
    r'^(what|define|explain|describe|tell me about)\s+(is|are|the|a|an)?\s*',
    r'^(how)\s+(does|do|would|can)\s+',
    r'^(why)\s+(is|are|do|does)\s+'
]


def load_knowledge() -> list[dict[str, Any]]:
    content_path = KB_DIR / 'subject_library.json'
    questions_path = KB_DIR / 'dsa_questions.json'
    knowledge: list[dict[str, Any]] = []

    if content_path.exists():
        with open(content_path, 'r', encoding='utf-8') as fd:
            content = json.load(fd)
        for item in content:
            source = f"{item['subject']} - {item['unit']}"
            knowledge.append({
                'kind': 'subject',
                'source': source,
                'text': ' '.join([
                    item.get('title', ''),
                    item.get('overview', ''),
                    ' '.join(item.get('topics', [])),
                    item.get('revision_notes', '')
                ])
            })
            for definition in item.get('definitions', []):
                knowledge.append({
                    'kind': 'definition',
                    'source': f"{definition.get('term')} ({source})",
                    'term': definition.get('term', ''),
                    'text': definition.get('definition', '')
                })
            for formula in item.get('formulas', []):
                knowledge.append({
                    'kind': 'formula',
                    'source': f"{formula.get('name')} formula ({source})",
                    'term': formula.get('name', ''),
                    'text': formula.get('formula', '')
                })
            for interview in item.get('interview_questions', []):
                knowledge.append({
                    'kind': 'interview_question',
                    'source': f"{item['subject']} interview question",
                    'term': interview.get('question', ''),
                    'text': f"{interview.get('question', '')} {interview.get('answer', '')}"
                })

    if questions_path.exists():
        with open(questions_path, 'r', encoding='utf-8') as fd:
            questions = json.load(fd)
        for question in questions:
            knowledge.append({
                'kind': 'dsa_problem',
                'source': f"{question['title']} ({question['topic']})",
                'title': question.get('title', ''),
                'topic': question.get('topic', ''),
                'statement': question.get('statement', ''),
                'solution': question.get('solution', ''),
                'sample_code': question.get('sample_code', ''),
                'examples': question.get('examples', []),
                'text': ' '.join([
                    question.get('title', ''),
                    question.get('topic', ''),
                    question.get('statement', ''),
                    question.get('solution', ''),
                    ' '.join(question.get('hints', [])),
                    ' '.join(question.get('tags', []))
                ])
            })

    return knowledge


def answer_query(query: str) -> dict[str, Any]:
    cleaned_query = query.strip()
    if not cleaned_query:
        return {
            'response': 'Ask me a DSA, DBMS, OS, web, or placement-prep question and I will break it down clearly.',
            'sources': []
        }

    knowledge: list[dict[str, Any]] | None = None
    if looks_like_specific_request(cleaned_query):
        knowledge = load_knowledge()
        knowledge_answer = answer_from_knowledge(cleaned_query, knowledge)
        if knowledge_answer:
            return knowledge_answer

    direct = find_direct_answer(cleaned_query)
    if direct:
        return {'response': direct, 'sources': []}

    if knowledge is None:
        knowledge = load_knowledge()
    knowledge_answer = answer_from_knowledge(cleaned_query, knowledge)
    if knowledge_answer:
        return knowledge_answer

    matches = rank_matches(cleaned_query, knowledge)
    if matches:
        top = matches[:3]
        response = build_ranked_response(cleaned_query, top)
        return {
            'response': response,
            'sources': [{'name': item['source'], 'snippet': item['text'][:140]} for item in top]
        }

    return {
        'response': generate_fallback_response(cleaned_query),
        'sources': []
    }


def tokenize(text: str) -> set[str]:
    return {
        token
        for token in re.findall(r'[a-z0-9]+', text.lower())
        if token not in STOP_WORDS and len(token) > 1
    }


def normalize_query(text: str) -> str:
    lowered = text.lower().strip()
    lowered = re.sub(r'[^a-z0-9+#.\s/-]', ' ', lowered)
    return re.sub(r'\s+', ' ', lowered).strip()


def strip_question_prefix(query: str) -> str:
    cleaned = query
    for pattern in QUESTION_PREFIXES:
        cleaned = re.sub(pattern, '', cleaned).strip()
    return cleaned.strip(' ?.')


def find_direct_answer(query: str) -> str | None:
    normalized = normalize_query(query)
    concept = strip_question_prefix(normalized)
    lookup_terms = {normalized, concept}
    lookup_terms.update(ALIASES.get(term, term) for term in list(lookup_terms))

    for key in sorted(DIRECT_ANSWERS, key=len, reverse=True):
        if any(term == key or key in term for term in lookup_terms):
            return DIRECT_ANSWERS[key]

    for alias, canonical in ALIASES.items():
        if alias in normalized:
            return DIRECT_ANSWERS.get(canonical)

    return None


def looks_like_specific_request(query: str) -> bool:
    tokens = tokenize(query)
    request_words = {'approach', 'code', 'complexity', 'example', 'input', 'output', 'program', 'python', 'solve'}
    return bool(tokens & request_words)


def answer_from_knowledge(query: str, knowledge: list[dict[str, Any]]) -> dict[str, Any] | None:
    concept = strip_question_prefix(normalize_query(query))
    query_tokens = tokenize(concept or query)
    if not query_tokens:
        return None

    for item in knowledge:
        if item.get('kind') not in {'definition', 'formula'}:
            continue
        term = normalize_query(item.get('term') or item['source'])
        term_tokens = tokenize(term)
        if concept == term or query_tokens == term_tokens or term_tokens <= query_tokens:
            label = item.get('term') or item['source']
            return {
                'response': f"{label}: {item['text']}",
                'sources': [{'name': item['source'], 'snippet': item['text'][:140]}]
            }

    matches = rank_matches(query, knowledge)
    if not matches:
        return None

    best = matches[0]
    if best.get('kind') == 'dsa_problem' and is_problem_query(query, best):
        return {
            'response': format_problem_answer(best, query),
            'sources': [{'name': best['source'], 'snippet': best['text'][:140]}]
        }
    if best.get('kind') == 'subject' and match_score(query, best) >= 3:
        return {
            'response': format_subject_answer(best),
            'sources': [{'name': best['source'], 'snippet': best['text'][:140]}]
        }
    return None


def match_score(query: str, item: dict[str, Any]) -> int:
    query_tokens = tokenize(query)
    source_tokens = tokenize(item['source'])
    text_tokens = tokenize(item['text'])
    return (len(query_tokens & source_tokens) * 3) + len(query_tokens & text_tokens)


def rank_matches(query: str, knowledge: list[dict[str, Any]]) -> list[dict[str, Any]]:
    query_tokens = tokenize(query)
    if not query_tokens:
        return []

    scored = []
    for item in knowledge:
        score = match_score(query, item)
        min_score = 1 if len(query_tokens) == 1 else 2
        if item.get('kind') == 'dsa_problem' and query_tokens <= {'time', 'space', 'complexity'}:
            min_score = 3
        if score >= min_score:
            scored.append((score, item))

    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [item for _, item in scored]


def is_problem_query(query: str, item: dict[str, Any]) -> bool:
    normalized = normalize_query(query)
    title = normalize_query(item.get('title', ''))
    topic = normalize_query(item.get('topic', ''))
    problem_words = {'code', 'solve', 'approach', 'problem', 'example', 'complexity', 'python'}
    return bool(title and title in normalized) or bool(topic and topic in normalized and tokenize(normalized) & problem_words)


def format_problem_answer(item: dict[str, Any], query: str) -> str:
    normalized = normalize_query(query)
    parts = [
        item.get('title') or item['source'],
        f"Problem: {item.get('statement', '').strip()}",
        f"Approach: {item.get('solution', '').strip()}"
    ]

    examples = item.get('examples') or []
    if examples and any(word in normalized for word in ['example', 'test', 'input', 'output']):
        for example in examples[:2]:
            parts.append(f"Example: input {example.get('input')} -> output {example.get('output')}")

    if item.get('sample_code') and any(word in normalized for word in ['code', 'python', 'implementation', 'program']):
        parts.append(f"Code:\n```python\n{item['sample_code']}\n```")

    return '\n\n'.join(part for part in parts if part.strip())


def format_subject_answer(item: dict[str, Any]) -> str:
    return f"{item['source']}: {item['text'][:520].strip()}"


def build_ranked_response(query: str, matches: list[dict[str, Any]]) -> str:
    best = matches[0]
    if best.get('kind') == 'dsa_problem':
        return format_problem_answer(best, query)
    if best.get('kind') in {'definition', 'formula'}:
        return f"{best.get('term', best['source'])}: {best['text']}"
    if len(matches) == 1:
        return format_subject_answer(best)
    return (
        f"I found these related topics for \"{query}\".\n\n"
        + '\n'.join([format_match(item) for item in matches])
        + '\n\nAsk with a specific topic name if you want code, examples, complexity, or an interview-style answer.'
    )


def format_match(item: dict[str, Any]) -> str:
    snippet = item['text'][:260].strip()
    suffix = '...' if len(item['text']) > 260 else ''
    return f"- {item['source']}: {snippet}{suffix}"


def generate_fallback_response(query: str) -> str:
    concept = strip_question_prefix(normalize_query(query))
    if concept and len(concept.split()) <= 5:
        return (
            f"I do not have a verified note for \"{query}\" yet, but here is a useful interview way to handle it: "
            f"define {concept}, explain where it is used, give a small example, then mention trade-offs or complexity if relevant. "
            'Try adding a subject area like DSA, DBMS, OS, Networks, React, or Python so I can give a more exact answer.'
        )
    return (
        f"I do not have an exact answer for \"{query}\" yet. Ask with the main concept name, or include the subject "
        'area and whether you want a definition, code approach, complexity, examples, or interview answer format.'
    )
