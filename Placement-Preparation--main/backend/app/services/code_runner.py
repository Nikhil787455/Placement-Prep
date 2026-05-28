import os
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Tuple

LANG_MAP = {
    'python': {
        'ext': 'py',
        'command': ['python3']
    },
    'java': {
        'ext': 'java',
        'compile': ['javac'],
        'command': ['java']
    },
    'c': {
        'ext': 'c',
        'compile': ['gcc', '-o'],
        'command': ['./a.out']
    }
}


def safe_run_code(language: str, code: str, stdin: str) -> Tuple[str, str, int]:
    language = language.lower()
    if language not in LANG_MAP:
        return '', 'Language not supported', 400
    settings = LANG_MAP[language]
    with tempfile.TemporaryDirectory() as tmpdir:
        workspace = Path(tmpdir)
        if language == 'python':
            file_path = workspace / f'code.{settings["ext"]}'
            file_path.write_text(code, encoding='utf-8')
            process = subprocess.run(settings['command'] + [str(file_path)], input=stdin.encode('utf-8'), capture_output=True, timeout=8)
            return process.stdout.decode('utf-8', 'ignore'), process.stderr.decode('utf-8', 'ignore'), process.returncode
        if language == 'java':
            file_path = workspace / 'Solution.java'
            file_path.write_text(code, encoding='utf-8')
            compile_result = subprocess.run(settings['compile'] + [str(file_path)], capture_output=True, timeout=10)
            if compile_result.returncode != 0:
                return '', compile_result.stderr.decode('utf-8', 'ignore'), compile_result.returncode
            process = subprocess.run(settings['command'] + ['-cp', str(workspace), 'Solution'], input=stdin.encode('utf-8'), capture_output=True, timeout=8)
            return process.stdout.decode('utf-8', 'ignore'), process.stderr.decode('utf-8', 'ignore'), process.returncode
        if language == 'c':
            file_path = workspace / f'code.{settings["ext"]}'
            file_path.write_text(code, encoding='utf-8')
            output_binary = workspace / 'a.out'
            compile_result = subprocess.run(settings['compile'] + [str(output_binary), str(file_path)], capture_output=True, timeout=10)
            if compile_result.returncode != 0:
                return '', compile_result.stderr.decode('utf-8', 'ignore'), compile_result.returncode
            process = subprocess.run([str(output_binary)], input=stdin.encode('utf-8'), capture_output=True, timeout=8)
            return process.stdout.decode('utf-8', 'ignore'), process.stderr.decode('utf-8', 'ignore'), process.returncode
    return '', 'Unable to execute code', 500
