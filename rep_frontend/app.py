import streamlit as st
import tempfile
import os

# Import your functions
from your_script import (
    clone_repo, extract_readme, list_files_with_line_counts,
    extract_python_symbols, extract_dependencies,
    get_source_codes, generate_pdf_report
)

st.set_page_config(page_title="GitHub Repo → PDF Report", page_icon="📄")

st.title("📄 GitHub Repository → PDF Project Report")

st.write("Enter a public GitHub repository URL and generate a full PDF report including:")
st.markdown("""
- README content  
- Dependencies  
- File list + line counts  
- Python functions & classes  
- Full source code  
""")

repo_url = st.text_input("GitHub Repository URL:", placeholder="https://github.com/user/repo")

if st.button("Generate PDF Report"):
    if not repo_url:
        st.error("Please enter a valid GitHub repository URL.")
    else:
        repo_name = repo_url.rstrip('/').split('/')[-1]
        progress = st.progress(0)
        status = st.empty()

        # Clone repo
        status.write("📥 Cloning repository...")
        repo_path = clone_repo(repo_url)
        progress.progress(10)

        # README
        status.write("📘 Reading README...")
        readme = extract_readme(repo_path)
        progress.progress(25)

        # Files
        status.write("📂 Scanning files...")
        files_info = list_files_with_line_counts(repo_path)
        progress.progress(40)

        # Python symbols
        status.write("🐍 Extracting functions/classes...")
        symbols = extract_python_symbols(repo_path)
        progress.progress(55)

        # Dependencies
        status.write("📦 Reading dependencies...")
        dependencies = extract_dependencies(repo_path)
        progress.progress(70)

        # Source code
        status.write("🧾 Fetching source code...")
        source_codes = get_source_codes(repo_path)
        progress.progress(85)

        # Generate PDF
        status.write("🖨️ Generating PDF report...")
        output_path = os.path.join(tempfile.gettempdir(), f"{repo_name}_report.pdf")
        generate_pdf_report(repo_name, readme, files_info, symbols, dependencies, source_codes, output_path)
        progress.progress(100)

        status.success("✅ PDF generation complete!")

        # Read file as bytes
        with open(output_path, "rb") as f:
            pdf_bytes = f.read()

        st.download_button(
            label="⬇️ Download PDF",
            data=pdf_bytes,
            file_name=f"{repo_name}_report.pdf",
            mime="application/pdf"
        )
