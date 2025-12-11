
# 📄 RepoScribe — GitHub Repository Analyzer & PDF Report Generator

**RepoScribe** is a powerful tool that automatically analyzes any public GitHub repository and generates a detailed, structured **PDF report**.
Perfect for developers, researchers, students, and auditors who need instant, high-level documentation of a codebase.

---

## 🚀 Features

### 🔍 **Repository Analysis**

* Clones any public GitHub repository
* Extracts README, file structure, and line counts
* Detects Python **functions** and **classes** using AST parsing
* Collects project **dependencies** (requirements.txt)
* Retrieves full source code from all `.py` files

### 📄 **Automatic PDF Report**

The generated PDF includes:

* Project title
* README content
* Dependency list
* Full file listing with line counts
* Python functions & class summaries
* Source code (optional to include)

### 🖥️ **Streamlit Front-End**

Comes with a clean and easy-to-use Streamlit UI:

* Enter a GitHub URL
* View progress in real time
* Download the generated PDF instantly

---

## 📦 Installation

```bash
git clone https://github.com/your-username/your-repo-name
cd your-repo-name
pip install -r requirements.txt
```

---

## ▶️ Usage (Streamlit UI)

```bash
streamlit run app.py
```

Then open your browser at:
`http://localhost:8501/`

Enter any GitHub URL and generate a PDF report.

---

## 🧩 File Structure

```
.
├── app.py              # Streamlit interface
├── your_script.py      # Core analysis & PDF generation logic
├── requirements.txt
└── README.md
```

---

## 🛠️ Technologies Used

* **Python**
* **Streamlit**
* **FPDF**
* **GitPython**
* **AST Module**
* **chardet**

---

## 🤝 Contributing

Contributions are welcome!
Feel free to open issues, submit PRs, or suggest new features.

---

## 📜 License

This project is licensed under the **MIT License**.



