# 📄 Python PDF Toolkit

A command-line **PDF Toolkit built with Python** that provides essential PDF management operations through a simple interactive menu. It allows users to merge multiple PDF files, view document metadata, add text watermarks, protect PDFs with passwords, and remove passwords from authorized PDF documents.

## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tools and Operations](#-tools-and-operations)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Installation and Setup](#-installation-and-setup)
- [How to Use](#-how-to-use)
- [Sample PDF Files](#-sample-pdf-files)
- [Important Notes](#-important-notes)
- [Future Improvements](#-future-improvements)
- [License](#-license)
- [Author](#-author)

## 📌 Overview

Python PDF Toolkit is a menu-driven command-line application designed to simplify common PDF operations without requiring separate PDF software.

The application provides five essential PDF utilities:

1. Merge multiple PDF documents into one file.
2. View PDF document metadata and page information.
3. Add customizable text watermarks with adjustable opacity.
4. Protect PDF documents using password encryption.
5. Remove password protection from PDFs when the correct password is provided and removal is authorized.

The application also includes input validation, duplicate file detection during merging, automatic output directory creation, and password input using hidden terminal prompts.

## ✨ Features

- 📚 **PDF Merger:** Combine multiple PDF documents into a single PDF file.
- 🔍 **Metadata Viewer:** Display PDF filename, page count, and available document metadata.
- 💧 **Text Watermark:** Add diagonal text watermarks to PDF pages with adjustable opacity.
- 🔐 **Password Protector:** Encrypt PDF documents with a user-defined password.
- 🔓 **Password Remover:** Remove password protection from authorized PDF documents using the correct existing password.
- 🛡️ **Input Validation:** Handle invalid file paths, unsupported extensions, empty filenames, and incorrect inputs.
- 🔄 **Automatic Output Management:** Create an output folder automatically and prevent accidental overwriting of existing files.
- 📄 **Multi-page Support:** Process PDF documents containing multiple pages.
- 🔑 **Secure Password Input:** Use Python's `getpass` module to hide password input in the terminal.

## 🛠️ Tools and Operations

| Option | Tool | Description |
|---|---|---|
| 1 | PDF Merger | Merge multiple PDF files into one document. |
| 2 | Metadata Viewer | View PDF information and metadata. |
| 3 | PDF Watermark | Add diagonal text watermarks with adjustable opacity. |
| 4 | Password Protector | Apply password encryption to PDF documents. |
| 5 | Password Remover | Remove existing password protection with the correct password. |
| 6 | Exit | Close the application. |

## 🛠️ Technologies Used

| Technology / Library | Purpose |
|---|---|
| Python 3 | Core programming language |
| PyPDF2 | PDF reading, writing, merging, encryption, and page processing |
| ReportLab | Generate PDF watermark pages |
| `os` | File and directory management |
| `pathlib` | Cross-platform file path handling |
| `getpass` | Hidden password input |
| `io.BytesIO` | In-memory PDF watermark generation |
| `copy` | Safe copying of watermark page objects |

## 📂 Project Structure

```text
python-pdf-toolkit/
│
├── pdf_toolkit.py       # Main Python application
├── file1.pdf            # Sample PDF document
├── file2.pdf            # Sample PDF document
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
├── LICENSE              # MIT License
└── .gitignore           # Files excluded from Git
```

## 🚀 Installation and Setup

### Prerequisites

- Python 3.10 or later recommended.
- Git installed on your system (optional, for cloning).

### 1. Clone the Repository

```bash
git clone https://github.com/rrrsahil/python-pdf-toolkit.git
```

### 2. Navigate to the Project Directory

```bash
cd python-pdf-toolkit
```

### 3. Create a Virtual Environment

**Windows:**

```bash
python -m venv .venv
```

Activate the environment:

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python pdf_toolkit.py
```

## 🕹️ How to Use

After running the application, an interactive menu appears:

```text
=============================================
             PYTHON PDF TOOLKIT
=============================================
1. Merge PDFs
2. View PDF Metadata
3. Add PDF Watermark
4. Protect PDF with Password
5. Remove PDF Password
6. Exit
=============================================
Enter your choice (1-6):
```

Choose an operation by entering its corresponding number.

### Example: Merge PDFs

1. Select option `1`.
2. Enter the number of PDF files.
3. Provide the paths of the PDF files.
4. Enter the output folder.
5. Enter the output PDF filename.
6. The merged PDF will be saved in the specified output folder.

### Example: Add Watermark

1. Select option `3`.
2. Enter the PDF file path.
3. Enter your watermark text.
4. Set opacity between `0.1` and `1`.
5. Specify the output folder and filename.
6. The watermarked PDF will be generated.

### Example: Password Protection

1. Select option `4`.
2. Enter the PDF file path.
3. Enter a new password.
4. Confirm the password.
5. Specify the output folder and filename.
6. The protected PDF will be generated.

The other operations follow the same interactive menu-based approach.

## 📁 Sample PDF Files

This repository includes two sample PDF documents:

- `file1.pdf`
- `file2.pdf`

These files can be used to test PDF merging, metadata viewing, watermarking, and password protection.

You can also provide your own PDF file paths when using the application.

## ⚠️ Important Notes

- Only PDF files are supported.
- Password-protected PDFs require the correct password for supported operations.
- Password removal should only be performed on documents you own or are authorized to modify.
- Keep your passwords secure. The application does not provide password recovery.
- Output filenames must be unique within the selected output directory.
- Password encryption settings and compatibility may vary across PDF readers.
- Always keep backup copies of important PDF documents.

## 🔮 Future Improvements

- Add a graphical user interface (GUI) using Tkinter or PyQt.
- Add PDF page splitting functionality.
- Add PDF compression.
- Extract text from PDF documents.
- Convert images into PDF files.
- Add PDF page rotation and deletion.
- Support batch PDF processing.
- Add a progress indicator for large PDF documents.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

## 👨‍💻 Author

**Alok Pandit**

GitHub: [@rrrsahil](https://github.com/rrrsahil)

---

If you find this project useful, consider giving it a ⭐ on GitHub!