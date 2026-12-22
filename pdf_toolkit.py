
import os
import copy
from pathlib import Path
from getpass import getpass
from io import BytesIO

from PyPDF2 import PdfReader, PdfWriter
from reportlab.pdfgen import canvas


# ==================================================
# COMMON FUNCTIONS
# ==================================================

def get_output_path():
    folder = input("Enter output folder (default: output): ").strip()
    folder = folder or "output"
    os.makedirs(folder, exist_ok=True)
    filename = input("Enter output PDF filename: ").strip()

    if not filename:
        print("Filename cannot be empty!")
        return None

    if not filename.lower().endswith(".pdf"):
        filename += ".pdf"

    path = Path(folder) / filename

    if path.exists():
        print("Output file already exists. Choose another name.")
        return None
    return path

def get_pdf_reader(filename, password_required=True):
    path = Path(filename)
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {filename}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are allowed!")
    reader = PdfReader(str(path))

    if reader.is_encrypted:
        if not password_required:
            raise ValueError("This PDF is password protected.")
        password = getpass("Enter PDF password: ")

        if not reader.decrypt(password):
            raise ValueError("Incorrect PDF password!")

    if len(reader.pages) == 0:
        raise ValueError("PDF contains no pages.")
    return reader

def write_pdf(writer, output_path):
    with open(output_path, "wb") as file:
        writer.write(file)

# ==================================================
# 1. PDF MERGER
# ==================================================

def merge_pdfs():
    print("\n========== PDF MERGER ==========")

    try:
        count = int(input("How many PDFs do you want to merge? "))
        if count <= 0:
            print("Please enter a valid number!")
            return
        pdfs = []

        for i in range(count):
            name = input(f"Enter PDF {i + 1} path: ").strip().strip('"')
            if not name.lower().endswith(".pdf"):
                print("Invalid PDF extension. Skipped!")
                continue
            if not os.path.isfile(name):
                print("File not found. Skipped!")
                continue
            if os.path.normcase(os.path.abspath(name)) in [
                os.path.normcase(os.path.abspath(p)) for p in pdfs
            ]:
                print("Duplicate PDF skipped!")
                continue
            pdfs.append(name)
        if not pdfs:
            print("No valid PDFs found!")
            return

        writer = PdfWriter()
        total_pages = 0
        successful = 0

        try:
            for i, pdf in enumerate(pdfs, start=1):
                print(f"\nProcessing {i}/{len(pdfs)}: {pdf}")
                reader = get_pdf_reader(pdf)
                writer.append(reader)
                total_pages += len(reader.pages)
                successful += 1
                print(f"Added successfully: {pdf}")

            if successful == 0:
                print("No PDFs could be merged!")
                return
            output = get_output_path()
            if not output:
                return

            write_pdf(writer, output)
            print("\nPDFs merged successfully!")
            print(f"Total PDFs: {successful}")
            print(f"Total Pages: {total_pages}")
            print(f"Saved at: {output.resolve()}")

        finally:
            writer.close()

    except Exception as e:
        print(f"Error: {e}")

# ==================================================
# 2. PDF METADATA VIEWER
# ==================================================

def metadata_viewer():
    print("\n========== PDF METADATA VIEWER ==========")

    try:
        filename = input("Enter PDF path: ").strip().strip('"')
        reader = get_pdf_reader(filename)
        metadata = reader.metadata
        print("\n---------- PDF INFORMATION ----------")
        print(f"File Name : {Path(filename).name}")
        print(f"Pages     : {len(reader.pages)}")
        if metadata:
            for key, value in metadata.items():
                print(f"{key}: {value}")
        else:
            print("No metadata available.")
        print("-------------------------------------")
    except Exception as e:
        print(f"Error: {e}")


# ==================================================
# 3. PDF TEXT WATERMARK
# ==================================================

def create_watermark(text, width, height, opacity):
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=(width, height))
    pdf.saveState()
    pdf.setFont("Helvetica-Bold", 35)
    pdf.setFillAlpha(opacity)
    pdf.translate(width / 2, height / 2)
    pdf.rotate(45)
    pdf.drawCentredString(0, 0, text)
    pdf.restoreState()
    pdf.save()
    buffer.seek(0)
    return PdfReader(buffer).pages[0]


def add_watermark():
    print("\n========== PDF WATERMARK ==========")
    writer = PdfWriter()

    try:
        filename = input("Enter PDF path: ").strip().strip('"')
        reader = get_pdf_reader(filename)
        watermark_text = input("Enter watermark text: ").strip()

        if not watermark_text:
            print("Watermark text cannot be empty!")
            return

        try:
            opacity = float(input("Enter opacity (0.1 to 1): "))
            if not 0.1 <= opacity <= 1:
                print("Opacity must be between 0.1 and 1.")
                return
        except ValueError:
            print("Invalid opacity!")
            return
        output = get_output_path()

        if not output:
            return
        for i, page in enumerate(reader.pages, start=1):

            print(f"Adding watermark to page {i}/{len(reader.pages)}")
            width = float(page.mediabox.width)
            height = float(page.mediabox.height)
            watermark = create_watermark(
                watermark_text, width, height, opacity
            )

            page.merge_page(copy.deepcopy(watermark))
            writer.add_page(page)

        write_pdf(writer, output)
        print(f"\nWatermark added successfully: {output.resolve()}")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        writer.close()


# ==================================================
# 4. PDF PASSWORD PROTECTOR
# ==================================================

def protect_pdf():
    print("\n========== PDF PASSWORD PROTECTOR ==========")
    writer = PdfWriter()

    try:
        filename = input("Enter PDF path: ").strip().strip('"')
        reader = get_pdf_reader(filename)
        password = getpass("Enter new PDF password: ")
        confirm = getpass("Confirm PDF password: ")
        if not password:
            print("Password cannot be empty!")
            return

        if password != confirm:
            print("Passwords do not match!")
            return
        output = get_output_path()

        if not output:
            return

        for page in reader.pages:
            writer.add_page(page)

        if reader.metadata:
            writer.add_metadata(dict(reader.metadata))
        writer.encrypt(
            user_password=password,
            owner_password=password
        )

        write_pdf(writer, output)
        print("\nPassword protection applied successfully!")
        print(f"Saved at: {output.resolve()}")

    except Exception as e:
        print(f"Error: {e}")
    finally:
        writer.close()


# ==================================================
# 5. PDF PASSWORD REMOVER
# ==================================================

def remove_password():
    print("\n========== PDF PASSWORD REMOVER ==========")
    writer = PdfWriter()

    try:
        filename = input("Enter PDF path: ").strip().strip('"')
        reader = PdfReader(filename)
        if not reader.is_encrypted:
            print("This PDF is not password protected!")
            return

        password = getpass("Enter existing PDF password: ")

        if not reader.decrypt(password):
            print("Incorrect password!")
            return
        output = get_output_path()

        if not output:
            return
        
        for page in reader.pages:
            writer.add_page(page)
            
        if reader.metadata:
            writer.add_metadata(dict(reader.metadata))
        write_pdf(writer, output)
        print("\nPassword removed successfully!")
        print(f"Saved at: {output.resolve()}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        writer.close()


# ==================================================
# MAIN MENU
# ==================================================

def main():
    while True:
        print("\n")
        print("=" * 45)
        print("             PYTHON PDF TOOLKIT")
        print("=" * 45)
        print("1. Merge PDFs")
        print("2. View PDF Metadata")
        print("3. Add PDF Watermark")
        print("4. Protect PDF with Password")
        print("5. Remove PDF Password")
        print("6. Exit")
        print("=" * 45)
        
        choice = input("Enter your choice (1-6): ").strip()
        if choice == "1":
            merge_pdfs()
        elif choice == "2":
            metadata_viewer()
        elif choice == "3":
            add_watermark()
        elif choice == "4":
            protect_pdf()
        elif choice == "5":
            remove_password()
        elif choice == "6":
            print("Thank you for using PDF Toolkit!")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()
