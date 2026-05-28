import json
import re
from pathlib import Path
from fastapi import APIRouter, HTTPException
from app.schemas.content import SubjectContentResponse

router = APIRouter(prefix='/library', tags=['library'])
DATA_FILE = Path(__file__).resolve().parents[1] / 'seed' / 'subject_library.json'

UNIT_BLUEPRINTS = {
    'memory management': {
        'subject': 'Operating Systems',
        'title': 'Memory Management in Operating Systems',
        'topics': ['Address spaces', 'Paging', 'Segmentation', 'Virtual memory', 'Page replacement', 'Thrashing'],
        'definitions': [
            {'term': 'Virtual Memory', 'definition': 'A memory abstraction that lets processes use a large logical address space independent of physical RAM.'},
            {'term': 'Page Fault', 'definition': 'An event that occurs when a referenced page is not currently in physical memory.'},
            {'term': 'Thrashing', 'definition': 'A condition where the system spends more time swapping pages than executing useful work.'}
        ],
        'formulas': [
            {'name': 'Effective Access Time', 'formula': 'EAT = hit_time + page_fault_rate * page_fault_service_time'},
            {'name': 'Page Number', 'formula': 'page_number = logical_address // page_size'}
        ]
    },
    'deadlock': {
        'subject': 'Operating Systems',
        'title': 'Deadlocks: Conditions, Prevention, Avoidance, and Recovery',
        'topics': ['Deadlock conditions', 'Resource allocation graph', 'Prevention', 'Avoidance', 'Banker algorithm', 'Detection and recovery'],
        'definitions': [
            {'term': 'Deadlock', 'definition': 'A state where processes wait indefinitely for resources held by one another.'},
            {'term': 'Circular Wait', 'definition': 'A deadlock condition where each process waits for a resource held by the next process in a cycle.'}
        ],
        'formulas': [{'name': 'Safe State', 'formula': 'A state is safe if at least one sequence can finish all processes.'}]
    },
    'transactions': {
        'subject': 'DBMS',
        'title': 'Transactions and ACID Properties',
        'topics': ['Transaction states', 'ACID', 'Serializability', 'Schedules', 'Locks', 'Recovery'],
        'definitions': [
            {'term': 'Transaction', 'definition': 'A logical unit of database work that must complete fully or not at all.'},
            {'term': 'Serializability', 'definition': 'A correctness condition where concurrent execution is equivalent to some serial order.'}
        ],
        'formulas': [{'name': 'Conflict Serializability', 'formula': 'Build precedence graph; cycle means not conflict serializable.'}]
    },
    'query optimization': {
        'subject': 'DBMS',
        'title': 'Query Optimization and Execution Plans',
        'topics': ['Parsing', 'Logical plans', 'Cost estimation', 'Indexes', 'Joins', 'Execution plans'],
        'definitions': [
            {'term': 'Query Optimizer', 'definition': 'The DBMS component that chooses an efficient execution strategy for a SQL query.'},
            {'term': 'Index Selectivity', 'definition': 'How well an index narrows down rows; higher selectivity usually improves performance.'}
        ],
        'formulas': [{'name': 'Selectivity', 'formula': 'selectivity = matching_rows / total_rows'}]
    },
    'dns': {
        'subject': 'Computer Networks',
        'title': 'Domain Name System (DNS)',
        'topics': ['DNS hierarchy', 'Recursive lookup', 'Iterative lookup', 'Records', 'Caching', 'TTL'],
        'definitions': [
            {'term': 'DNS', 'definition': 'A distributed naming system that maps domain names to IP addresses and other records.'},
            {'term': 'TTL', 'definition': 'Time to live, which controls how long a DNS answer can be cached.'}
        ],
        'formulas': [{'name': 'Cache Expiry', 'formula': 'cache_valid_until = response_time + TTL'}]
    },
    'http https': {
        'subject': 'Computer Networks',
        'title': 'HTTP, HTTPS, and Web Communication',
        'topics': ['HTTP methods', 'Status codes', 'Headers', 'Cookies', 'TLS', 'HTTPS handshake'],
        'definitions': [
            {'term': 'HTTP', 'definition': 'A stateless application-layer protocol used to transfer web resources.'},
            {'term': 'HTTPS', 'definition': 'HTTP secured with TLS encryption, authentication, and integrity checks.'}
        ],
        'formulas': [{'name': 'HTTP Request Line', 'formula': 'METHOD path HTTP/version'}]
    },
    'trees': {
        'subject': 'DSA',
        'title': 'Trees and Binary Tree Traversals',
        'topics': ['Tree terminology', 'Binary trees', 'BST', 'Traversals', 'Height', 'Recursion'],
        'definitions': [
            {'term': 'Tree', 'definition': 'A hierarchical data structure made of nodes connected by edges without cycles.'},
            {'term': 'Binary Search Tree', 'definition': 'A binary tree where left values are smaller and right values are larger than the root.'}
        ],
        'formulas': [{'name': 'Max Nodes at Level i', 'formula': '2^i for a binary tree'}]
    },
    'graphs': {
        'subject': 'DSA',
        'title': 'Graphs, Traversals, and Shortest Paths',
        'topics': ['Graph representation', 'BFS', 'DFS', 'Topological sort', 'Dijkstra', 'Cycle detection'],
        'definitions': [
            {'term': 'Graph', 'definition': 'A structure of vertices connected by edges; edges may be directed or weighted.'},
            {'term': 'BFS', 'definition': 'Breadth-first search explores neighbors level by level using a queue.'}
        ],
        'formulas': [{'name': 'Adjacency Matrix Space', 'formula': 'O(V^2)'}]
    }
}

@router.get('/', response_model=list[SubjectContentResponse])
def list_library():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, 'r', encoding='utf-8') as fd:
        return [enrich_unit(item) for item in json.load(fd)]

@router.get('/{subject}/{unit}', response_model=SubjectContentResponse)
def get_unit(subject: str, unit: str):
    items = []
    if DATA_FILE.exists():
        with open(DATA_FILE, 'r', encoding='utf-8') as fd:
            items = json.load(fd)

    requested_subject = normalize_slug(subject)
    requested_unit = normalize_slug(unit)
    item = next(
        (
            entry for entry in items
            if normalize_slug(entry['subject']) == requested_subject
            and normalize_slug(entry['unit']) == requested_unit
        ),
        None
    )
    if item:
        return enrich_unit(item)
    return generate_unit(requested_subject, requested_unit)


def normalize_slug(value: str) -> str:
    cleaned = re.sub(r'[-_]+', ' ', value.lower())
    return re.sub(r'\s+', ' ', cleaned).strip()


def title_from_slug(value: str) -> str:
    acronyms = {'dbms': 'DBMS', 'dsa': 'DSA', 'tcp': 'TCP', 'ip': 'IP', 'dns': 'DNS', 'http': 'HTTP', 'https': 'HTTPS'}
    return ' '.join(acronyms.get(word, word.capitalize()) for word in value.split())


def enrich_unit(item: dict) -> dict:
    safe_item = {
        'supplemental_links': [],
        'topics': [],
        'definitions': [],
        'formulas': [],
        'interview_questions': [],
        'practice_prompts': [],
        **item
    }
    safe_item['detailed_sections'] = item.get('detailed_sections') or build_detailed_sections(
        safe_item['subject'],
        safe_item['unit'],
        safe_item['topics'],
        safe_item['overview']
    )
    return safe_item


def generate_unit(subject_slug: str, unit_slug: str) -> dict:
    blueprint = UNIT_BLUEPRINTS.get(unit_slug, {})
    subject = blueprint.get('subject') or title_from_slug(subject_slug)
    unit = title_from_slug(unit_slug)
    title = blueprint.get('title') or f'{unit}: Complete Unit Notes'
    topics = blueprint.get('topics') or [
        f'Core idea of {unit}',
        f'Architecture and workflow of {unit}',
        f'Important terms used in {unit}',
        f'Common interview problems from {unit}',
        f'Practical examples and mistakes in {unit}'
    ]
    definitions = blueprint.get('definitions') or [
        {'term': unit, 'definition': f'{unit} is a core concept in {subject} that connects theory, implementation, and interview problem solving.'},
        {'term': 'Use Case', 'definition': f'A practical situation where {unit} affects design decisions, performance, or correctness.'}
    ]
    formulas = blueprint.get('formulas') or [{'name': 'Complexity Lens', 'formula': 'Analyze time, space, reliability, and trade-offs.'}]
    overview = (
        f'This unit explains {unit} in {subject} from fundamentals to interview-level application. '
        f'It covers definitions, workflow, examples, diagrams you can draw in exams, common mistakes, '
        f'and practical reasoning patterns used in placements.'
    )
    return {
        'id': 9000 + sum(ord(char) for char in f'{subject_slug}:{unit_slug}') % 999,
        'subject': subject,
        'unit': unit,
        'title': title,
        'overview': overview,
        'topics': topics,
        'definitions': definitions,
        'formulas': formulas,
        'interview_questions': build_interview_questions(unit),
        'revision_notes': build_revision_notes(unit, topics),
        'practice_prompts': build_practice_prompts(unit),
        'supplemental_links': [{'title': 'GeeksforGeeks reference', 'url': 'https://www.geeksforgeeks.org/'}],
        'detailed_sections': build_detailed_sections(subject, unit, topics, overview)
    }


def build_detailed_sections(subject: str, unit: str, topics: list[str], overview: str) -> list[dict[str, str]]:
    base_topics = topics or [unit]
    sections = [
        ('Learning outcomes', 'By the end of this part, you should be able to define the concept, explain why it exists, and solve a small exam or interview problem from it.'),
        ('Where this unit fits', f'In {subject}, this topic connects the basic theory to practical implementation decisions. It helps you understand how systems behave beyond definitions.'),
        ('Core intuition', 'Build intuition by asking what problem is being solved, what resources are being managed, and what happens when the simple solution fails.'),
        ('Important terminology', 'Terms are important because interviewers often test whether you can use precise language. Write each term, its meaning, and one example.'),
        ('Step-by-step workflow', 'A workflow answer should move in order: input or trigger, internal processing, decision points, output, and failure handling.'),
        ('Worked example', 'Use a small example with concrete values. Walk through each step slowly and show how the result changes after every decision.'),
        ('Common algorithms or mechanisms', 'Focus on the mechanism rather than memorizing names. Mention the rule used, the data tracked, and the final condition.'),
        ('Data structures and design choices', 'Most units involve a representation choice. Compare the simple representation with the optimized one and explain when each is better.'),
        ('Performance analysis', 'Discuss time, space, latency, throughput, storage, or reliability depending on the subject. Good answers mention the bottleneck.'),
        ('Trade-offs', 'Every design improves one property while weakening another. Explain the trade-off clearly instead of saying one approach is always best.'),
        ('Real-world applications', 'Connect the topic to databases, operating systems, web apps, distributed systems, compilers, or interview-style coding platforms.'),
        ('Exam-focused explanation', 'For exams, structure the answer with definition, diagram, points, example, advantages, limitations, and conclusion.'),
        ('Interview explanation pattern', 'For interviews, start simple, then go deeper only when asked. Use a two-minute explanation followed by one practical example.'),
        ('Common mistakes', 'Avoid vague definitions, missing edge cases, skipping diagrams, ignoring complexity, and memorizing without understanding the workflow.'),
        ('Practice checklist', 'Revise definitions, solve one problem, explain aloud, draw a diagram, and write three mistakes to avoid before moving on.'),
        ('Mini case study', 'Imagine a small product or system using this concept. Identify the input, constraints, implementation choice, and expected behavior.'),
        ('Revision summary', 'Compress the unit into short notes: what it is, why it matters, how it works, where it is used, and what can go wrong.'),
        ('Next topics to learn', 'After this unit, move to connected topics so the concept becomes part of a larger mental model instead of an isolated definition.')
    ]
    detailed = []
    for index, (heading, guidance) in enumerate(sections, start=1):
        focus = base_topics[(index - 1) % len(base_topics)]
        detailed.append({
            'heading': f'{index}. {heading}',
            'body': (
                f'{heading} for {unit} focuses on {focus}. {guidance} {overview} '
                f'For placement preparation, connect {focus} with a practical scenario, then mention the main benefit, '
                f'the limitation, and the condition where this idea becomes important. A strong written answer should include '
                f'key terms, a compact diagram or table when useful, and a closing line about trade-offs. For revision, convert '
                f'this section into 5-7 bullet points and practice explaining it aloud without reading.'
            )
        })
    return detailed


def build_interview_questions(unit: str) -> list[dict[str, str]]:
    return [
        {
            'question': f'Explain {unit} in simple terms.',
            'answer': f'Start with the definition, explain the problem it solves, describe the workflow, and finish with one real example and one trade-off.'
        },
        {
            'question': f'What are the common mistakes in {unit}?',
            'answer': f'Common mistakes include memorizing terms without understanding flow, skipping examples, and not discussing performance or design trade-offs.'
        },
        {
            'question': f'How would you revise {unit} for placements?',
            'answer': f'Prepare a one-page summary, solve two applied questions, and practice explaining the concept aloud in under two minutes.'
        }
    ]


def build_revision_notes(unit: str, topics: list[str]) -> str:
    return (
        f'For {unit}, revise the definition, workflow, examples, and trade-offs. '
        f'Important subtopics: {", ".join(topics[:6])}. Keep one short answer for exams and one deeper answer for interviews.'
    )


def build_practice_prompts(unit: str) -> list[str]:
    return [
        f'Write a two-minute interview answer for {unit}.',
        f'Draw a simple diagram or flow for {unit}.',
        f'List three advantages and three limitations of {unit}.',
        f'Solve one exam-style numerical or scenario question on {unit}.'
    ]
