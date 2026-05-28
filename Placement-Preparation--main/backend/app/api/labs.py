import re
import sqlite3
from typing import Any

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix='/labs', tags=['labs'])

SQL_SCHEMA = """
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    gpa REAL NOT NULL
);

CREATE TABLE courses (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    credits INTEGER NOT NULL
);

CREATE TABLE enrollments (
    student_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,
    grade TEXT NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (course_id) REFERENCES courses(id)
);

CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary INTEGER NOT NULL,
    manager_id INTEGER
);

CREATE TABLE projects (
    id INTEGER PRIMARY KEY,
    employee_id INTEGER NOT NULL,
    project_name TEXT NOT NULL,
    hours INTEGER NOT NULL,
    FOREIGN KEY (employee_id) REFERENCES employees(id)
);

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    order_date TEXT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

CREATE TABLE order_items (
    order_id INTEGER NOT NULL,
    product_name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    unit_price REAL NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id)
);
"""

SQL_SEED = """
INSERT INTO students VALUES
    (1, 'Asha', 'Computer Science', 9.1),
    (2, 'Ravi', 'Computer Science', 8.4),
    (3, 'Meera', 'Information Technology', 8.8),
    (4, 'Kabir', 'Electronics', 7.9),
    (5, 'Nisha', 'Computer Science', 9.4),
    (6, 'Omar', 'Information Technology', 7.6),
    (7, 'Dia', 'Computer Science', 8.7);

INSERT INTO courses VALUES
    (101, 'Database Systems', 4),
    (102, 'Operating Systems', 4),
    (103, 'Computer Networks', 3),
    (104, 'Machine Learning', 3),
    (105, 'Compiler Design', 4);

INSERT INTO enrollments VALUES
    (1, 101, 'A'),
    (1, 102, 'A'),
    (1, 103, 'B'),
    (2, 101, 'B'),
    (2, 103, 'A'),
    (3, 102, 'A'),
    (3, 104, 'A'),
    (5, 101, 'A'),
    (5, 102, 'A'),
    (5, 104, 'B'),
    (7, 101, 'B'),
    (7, 102, 'A');

INSERT INTO employees VALUES
    (1, 'Isha', 'Engineering', 120000, NULL),
    (2, 'Arjun', 'Engineering', 95000, 1),
    (3, 'Fatima', 'Data', 110000, 1),
    (4, 'Karan', 'Data', 95000, 3),
    (5, 'Leela', 'Support', 70000, 1),
    (6, 'Manav', 'Engineering', 105000, 2);

INSERT INTO projects VALUES
    (1, 2, 'API Gateway', 38),
    (2, 2, 'Auth Service', 24),
    (3, 3, 'Analytics Mart', 42),
    (4, 4, 'Forecast Model', 30),
    (5, 6, 'Placement Portal', 48),
    (6, 5, 'Helpdesk Automation', 25);

INSERT INTO customers VALUES
    (1, 'Nova College', 'Pune'),
    (2, 'Zen Labs', 'Bengaluru'),
    (3, 'Orbit School', 'Chennai'),
    (4, 'Pixel Works', 'Pune');

INSERT INTO orders VALUES
    (201, 1, '2026-01-10'),
    (202, 2, '2026-01-12'),
    (203, 1, '2026-02-05'),
    (204, 3, '2026-02-11'),
    (205, 4, '2026-02-19');

INSERT INTO order_items VALUES
    (201, 'Keyboard', 4, 1200),
    (201, 'Mouse', 4, 650),
    (202, 'Monitor', 2, 9500),
    (202, 'Keyboard', 2, 1200),
    (203, 'Laptop Stand', 5, 1800),
    (204, 'Mouse', 10, 650),
    (205, 'Monitor', 1, 9500),
    (205, 'Laptop Stand', 2, 1800);
"""

SQL_CHALLENGES = [
    {
        'id': 'cs-students',
        'title': 'Computer Science Students',
        'difficulty': 'Easy',
        'concept': 'WHERE and ORDER BY',
        'tables': ['students'],
        'prompt': 'List id and name for students in Computer Science, ordered by id.',
        'starter_query': 'SELECT id, name\nFROM students\nWHERE department = \'Computer Science\'\nORDER BY id;',
        'expected_query': 'SELECT id, name FROM students WHERE department = \'Computer Science\' ORDER BY id;'
    },
    {
        'id': 'high-gpa',
        'title': 'High GPA Leaderboard',
        'difficulty': 'Easy',
        'concept': 'Filtering numeric values',
        'tables': ['students'],
        'prompt': 'Show student names and GPA values for students with GPA at least 8.5, highest GPA first.',
        'starter_query': 'SELECT name, gpa\nFROM students\nWHERE gpa >= 8.5\nORDER BY gpa DESC;',
        'expected_query': 'SELECT name, gpa FROM students WHERE gpa >= 8.5 ORDER BY gpa DESC;'
    },
    {
        'id': 'course-enrollments',
        'title': 'Enrollment Count by Course',
        'difficulty': 'Medium',
        'concept': 'JOIN, GROUP BY, COUNT',
        'tables': ['courses', 'enrollments'],
        'prompt': 'For every course with enrollments, show title and enrollment_count. Sort by enrollment_count descending, then title.',
        'starter_query': 'SELECT c.title, COUNT(*) AS enrollment_count\nFROM courses c\nJOIN enrollments e ON e.course_id = c.id\nGROUP BY c.id, c.title\nORDER BY enrollment_count DESC, c.title;',
        'expected_query': 'SELECT c.title, COUNT(*) AS enrollment_count FROM courses c JOIN enrollments e ON e.course_id = c.id GROUP BY c.id, c.title ORDER BY enrollment_count DESC, c.title;'
    },
    {
        'id': 'students-without-courses',
        'title': 'Students Without Courses',
        'difficulty': 'Medium',
        'concept': 'LEFT JOIN anti join',
        'tables': ['students', 'enrollments'],
        'prompt': 'Find students who are not enrolled in any course. Return id and name ordered by id.',
        'starter_query': 'SELECT s.id, s.name\nFROM students s\nLEFT JOIN enrollments e ON e.student_id = s.id\nWHERE e.course_id IS NULL\nORDER BY s.id;',
        'expected_query': 'SELECT s.id, s.name FROM students s LEFT JOIN enrollments e ON e.student_id = s.id WHERE e.course_id IS NULL ORDER BY s.id;'
    },
    {
        'id': 'department-gpa',
        'title': 'Average GPA by Department',
        'difficulty': 'Medium',
        'concept': 'GROUP BY and HAVING',
        'tables': ['students'],
        'prompt': 'Show each department and its average GPA rounded to 2 decimals where average GPA is at least 8.0. Sort alphabetically.',
        'starter_query': 'SELECT department, ROUND(AVG(gpa), 2) AS avg_gpa\nFROM students\nGROUP BY department\nHAVING AVG(gpa) >= 8.0\nORDER BY department;',
        'expected_query': 'SELECT department, ROUND(AVG(gpa), 2) AS avg_gpa FROM students GROUP BY department HAVING AVG(gpa) >= 8.0 ORDER BY department;'
    },
    {
        'id': 'both-dbms-os',
        'title': 'Students Taking DBMS and OS',
        'difficulty': 'Medium',
        'concept': 'JOIN with HAVING',
        'tables': ['students', 'courses', 'enrollments'],
        'prompt': 'Return names of students enrolled in both Database Systems and Operating Systems, ordered by name.',
        'starter_query': 'SELECT s.name\nFROM students s\nJOIN enrollments e ON e.student_id = s.id\nJOIN courses c ON c.id = e.course_id\nWHERE c.title IN (\'Database Systems\', \'Operating Systems\')\nGROUP BY s.id, s.name\nHAVING COUNT(DISTINCT c.title) = 2\nORDER BY s.name;',
        'expected_query': 'SELECT s.name FROM students s JOIN enrollments e ON e.student_id = s.id JOIN courses c ON c.id = e.course_id WHERE c.title IN (\'Database Systems\', \'Operating Systems\') GROUP BY s.id, s.name HAVING COUNT(DISTINCT c.title) = 2 ORDER BY s.name;'
    },
    {
        'id': 'empty-courses',
        'title': 'Courses With No Students',
        'difficulty': 'Medium',
        'concept': 'LEFT JOIN with NULL',
        'tables': ['courses', 'enrollments'],
        'prompt': 'List course titles that currently have no enrolled students, ordered by title.',
        'starter_query': 'SELECT c.title\nFROM courses c\nLEFT JOIN enrollments e ON e.course_id = c.id\nWHERE e.student_id IS NULL\nORDER BY c.title;',
        'expected_query': 'SELECT c.title FROM courses c LEFT JOIN enrollments e ON e.course_id = c.id WHERE e.student_id IS NULL ORDER BY c.title;'
    },
    {
        'id': 'second-highest-salary',
        'title': 'Second Highest Salary',
        'difficulty': 'Hard',
        'concept': 'Subquery',
        'tables': ['employees'],
        'prompt': 'Return employee name and salary for everyone earning the second highest distinct salary.',
        'starter_query': 'SELECT name, salary\nFROM employees\nWHERE salary = (\n  SELECT DISTINCT salary\n  FROM employees\n  ORDER BY salary DESC\n  LIMIT 1 OFFSET 1\n)\nORDER BY name;',
        'expected_query': 'SELECT name, salary FROM employees WHERE salary = (SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1) ORDER BY name;'
    },
    {
        'id': 'manager-map',
        'title': 'Employee Manager Map',
        'difficulty': 'Medium',
        'concept': 'Self join',
        'tables': ['employees'],
        'prompt': 'Show employee and manager names for employees who have a manager. Order by employee name.',
        'starter_query': 'SELECT e.name AS employee, m.name AS manager\nFROM employees e\nJOIN employees m ON m.id = e.manager_id\nORDER BY e.name;',
        'expected_query': 'SELECT e.name AS employee, m.name AS manager FROM employees e JOIN employees m ON m.id = e.manager_id ORDER BY e.name;'
    },
    {
        'id': 'department-project-hours',
        'title': 'Project Hours by Department',
        'difficulty': 'Medium',
        'concept': 'JOIN and SUM',
        'tables': ['employees', 'projects'],
        'prompt': 'Calculate total project hours per department. Return department and total_hours, highest total first.',
        'starter_query': 'SELECT e.department, SUM(p.hours) AS total_hours\nFROM employees e\nJOIN projects p ON p.employee_id = e.id\nGROUP BY e.department\nORDER BY total_hours DESC;',
        'expected_query': 'SELECT e.department, SUM(p.hours) AS total_hours FROM employees e JOIN projects p ON p.employee_id = e.id GROUP BY e.department ORDER BY total_hours DESC;'
    },
    {
        'id': 'product-revenue',
        'title': 'Product Revenue',
        'difficulty': 'Medium',
        'concept': 'Aggregation expression',
        'tables': ['order_items'],
        'prompt': 'Show product_name and revenue for each product. Revenue is quantity multiplied by unit_price. Sort by revenue descending.',
        'starter_query': 'SELECT product_name, SUM(quantity * unit_price) AS revenue\nFROM order_items\nGROUP BY product_name\nORDER BY revenue DESC;',
        'expected_query': 'SELECT product_name, SUM(quantity * unit_price) AS revenue FROM order_items GROUP BY product_name ORDER BY revenue DESC;'
    },
    {
        'id': 'customer-spend',
        'title': 'Customer Spend Above 10000',
        'difficulty': 'Hard',
        'concept': 'Multi-table joins and HAVING',
        'tables': ['customers', 'orders', 'order_items'],
        'prompt': 'Find customers whose total spend is above 10000. Return name and total_spend ordered by total_spend descending.',
        'starter_query': 'SELECT c.name, SUM(oi.quantity * oi.unit_price) AS total_spend\nFROM customers c\nJOIN orders o ON o.customer_id = c.id\nJOIN order_items oi ON oi.order_id = o.id\nGROUP BY c.id, c.name\nHAVING total_spend > 10000\nORDER BY total_spend DESC;',
        'expected_query': 'SELECT c.name, SUM(oi.quantity * oi.unit_price) AS total_spend FROM customers c JOIN orders o ON o.customer_id = c.id JOIN order_items oi ON oi.order_id = o.id GROUP BY c.id, c.name HAVING total_spend > 10000 ORDER BY total_spend DESC;'
    }
]

FORBIDDEN_SQL = re.compile(
    r'\b(attach|alter|create|delete|detach|drop|insert|pragma|reindex|replace|truncate|update|vacuum)\b',
    re.IGNORECASE
)


class SQLRunRequest(BaseModel):
    challenge_id: str
    query: str


class SQLRunResponse(BaseModel):
    correct: bool
    message: str
    columns: list[str] = []
    rows: list[list[Any]] = []
    expected_columns: list[str] = []
    expected_rows: list[list[Any]] = []
    error: str | None = None


def public_challenge(challenge: dict[str, Any]) -> dict[str, Any]:
    clean = {key: value for key, value in challenge.items() if key != 'expected_query'}
    expected_columns, _ = execute_sql(challenge['expected_query'])
    clean['expected_columns'] = expected_columns
    clean['schema'] = SQL_SCHEMA.strip()
    return clean


@router.get('/sql')
def list_sql_challenges():
    return [public_challenge(challenge) for challenge in SQL_CHALLENGES]


@router.post('/sql/run', response_model=SQLRunResponse)
def run_sql_challenge(request: SQLRunRequest):
    challenge = next((item for item in SQL_CHALLENGES if item['id'] == request.challenge_id), None)
    if not challenge:
        raise HTTPException(status_code=404, detail='SQL challenge not found')

    validation_error = validate_readonly_query(request.query)
    if validation_error:
        return {
            'correct': False,
            'message': validation_error,
            'error': validation_error
        }

    try:
        columns, rows = execute_sql(request.query)
        expected_columns, expected_rows = execute_sql(challenge['expected_query'])
    except sqlite3.Error as exc:
        return {
            'correct': False,
            'message': 'SQLite could not run this query yet.',
            'error': str(exc)
        }

    correct = columns == expected_columns and rows == expected_rows
    if correct:
        message = 'Correct. Your query returned the expected result.'
    elif rows == expected_rows:
        message = 'Rows match, but column names or order do not match the expected output.'
    else:
        message = 'Not quite yet. Compare your output with the expected result and adjust the query.'

    return {
        'correct': correct,
        'message': message,
        'columns': columns,
        'rows': rows,
        'expected_columns': expected_columns,
        'expected_rows': expected_rows
    }


def validate_readonly_query(query: str) -> str | None:
    clean = query.strip()
    if not clean:
        return 'Write a SELECT query before running.'
    if len(clean) > 5000:
        return 'Keep the query under 5000 characters.'
    if not re.match(r'^(select|with)\b', clean, re.IGNORECASE):
        return 'Only SELECT or WITH queries are allowed in the practice lab.'
    if FORBIDDEN_SQL.search(clean):
        return 'Schema changes and data modification statements are blocked in this lab.'
    return None


def execute_sql(query: str) -> tuple[list[str], list[list[Any]]]:
    with sqlite3.connect(':memory:') as connection:
        connection.executescript(SQL_SCHEMA)
        connection.executescript(SQL_SEED)
        connection.execute('PRAGMA query_only = ON')
        statement_count = 0

        def stop_long_queries() -> int:
            nonlocal statement_count
            statement_count += 1
            return 1 if statement_count > 20000 else 0

        connection.set_progress_handler(stop_long_queries, 1000)
        cursor = connection.execute(query)
        columns = [description[0] for description in cursor.description or []]
        rows = [list(row) for row in cursor.fetchmany(200)]
        return columns, rows
