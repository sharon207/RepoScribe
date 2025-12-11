import os
import git
import shutil
import ast
import chardet
import tempfile
from fpdf import FPDF

# ---------------------------------------------------
# Safe text encoding helper
# ---------------------------------------------------
def safe_text(text):
    return text.encode('latin-1', 'replace').decode('latin-1')


# ---------------------------------------------------
# Clone GitHub repository
# ---------------------------------------------------
def clone_repo(repo_url, clone_dir=None):
    if not clone_dir:
        clone_dir = tempfile.mkdtemp(prefix='github_clone_')
    if os.path.exists(clone_dir):
        try:
            shutil.rmtree(clone_dir)
        except Exception as e:
            print(f"Warning: Couldn't delete previous clone: {e}")
    git.Repo.clone_from(repo_url, clone_dir)
    return clone_dir


# ---------------------------------------------------
# Extract README.md
# ---------------------------------------------------
def extract_readme(repo_path):
    readme_path = os.path.join(repo_path, 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    return "No README.md found."


# ---------------------------------------------------
# List files + line counts
# ---------------------------------------------------
def list_files_with_line_counts(repo_path):
    file_info = []
    for root, dirs, files in os.walk(repo_path):
        for file in files:
            full_path = os.path.join(root, file)

            # ignore .git
            if ".git" in full_path:
                continue

            rel_path = os.path.relpath(full_path, repo_path)
            try:
                with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                    lines = f.readlines()
                    line_count = len(lines)
            except:
                line_count = 0

            file_info.append((rel_path, line_count))
    return file_info


# ---------------------------------------------------
# Python functions & classes
# ---------------------------------------------------
def extract_python_symbols(repo_path):
    symbols = {}
    for root, dirs, files in os.walk(repo_path):
        for file in files:
            if file.endswith('.py'):
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, repo_path)

                try:
                    with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                        tree = ast.parse(f.read())

                    funcs = [node.name for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
                    classes = [node.name for node in ast.walk(tree) if isinstance(node, ast.ClassDef)]

                    symbols[rel_path] = {'functions': funcs, 'classes': classes}

                except:
                    symbols[rel_path] = {'functions': [], 'classes': []}
    return symbols


# ---------------------------------------------------
# Read dependencies (requirements.txt)
# ---------------------------------------------------
def extract_dependencies(repo_path):
    req_path = os.path.join(repo_path, 'requirements.txt')
    if os.path.exists(req_path):

        # Detect encoding
        with open(req_path, 'rb') as f:
            raw_data = f.read()
            encoding = chardet.detect(raw_data)['encoding']

        with open(req_path, 'r', encoding=encoding, errors='ignore') as f:
            return [line.strip() for line in f if line.strip()]

    return ["No requirements.txt found."]


# ---------------------------------------------------
# Pull Python source code
# ---------------------------------------------------
def get_source_codes(repo_path):
    code_dict = {}
    for root, dirs, files in os.walk(repo_path):
        for file in files:
            if file.endswith('.py'):
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, repo_path)

                try:
                    with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                        code = f.read()
                    code_dict[rel_path] = code

                except:
                    code_dict[rel_path] = "[Error reading file]"
    return code_dict


# ---------------------------------------------------
# Generate project PDF
# ---------------------------------------------------
def generate_pdf_report(repo_name, readme_content, files_info, symbols, dependencies, source_codes, output_path='project_report.pdf'):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt=safe_text(f"Project Report: {repo_name}"), ln=True, align='C')
    pdf.ln(10)

    # README
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, txt="README:", ln=True)
    pdf.set_font("Arial", size=10)
    pdf.multi_cell(0, 10, safe_text(readme_content))
    pdf.ln(5)

    # Dependencies
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, txt="Dependencies:", ln=True)
    pdf.set_font("Arial", size=10)
    for dep in dependencies:
        pdf.cell(200, 8, txt=safe_text(f"- {dep}"), ln=True)
    pdf.ln(5)

    # Files info
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, txt="Files and Line Counts:", ln=True)
    pdf.set_font("Arial", size=10)
    for path, lines in files_info:
        pdf.cell(200, 8, txt=safe_text(f"{path} - {lines} lines"), ln=True)
    pdf.ln(5)

    # Python symbols
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, txt="Python Functions and Classes:", ln=True)
    pdf.set_font("Arial", size=10)
    for file, content in symbols.items():
        if content['functions'] or content['classes']:
            pdf.cell(200, 8, txt=safe_text(f"{file}:"), ln=True)
            if content['functions']:
                pdf.cell(200, 8, txt=safe_text(f"  Functions: {', '.join(content['functions'])}"), ln=True)
            if content['classes']:
                pdf.cell(200, 8, txt=safe_text(f"  Classes: {', '.join(content['classes'])}"), ln=True)
            pdf.ln(2)

    # Source Code Section
    pdf.add_page()
    pdf.set_font("Arial", 'B', 12)
    pdf.cell(200, 10, txt="Full Source Code:", ln=True)
    pdf.ln(5)

    for file, code in source_codes.items():
        pdf.set_font("Arial", 'B', 11)
        pdf.multi_cell(0, 8, safe_text(f"\n{file}\n{'=' * len(file)}"))

        pdf.set_font("Courier", size=8)
        for line in code.splitlines():
            pdf.multi_cell(0, 5, safe_text(line))

        pdf.add_page()

    pdf.output(output_path)
    return output_path
