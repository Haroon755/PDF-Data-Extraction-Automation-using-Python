import pdfplumber
import pandas as pd

# PDF file ka path
pdf_path = "sample.pdf"

all_text = []

# PDF open karo
with pdfplumber.open(pdf_path) as pdf:
    for page_number, page in enumerate(pdf.pages, start=1):
        text = page.extract_text()
        if text:
            lines = text.split("\n")
            for line in lines:
                cleaned_line = line.strip()
                if cleaned_line:
                    all_text.append({
                        "Page": page_number,
                        "Content": cleaned_line
                    })

# DataFrame banao
df = pd.DataFrame(all_text)

# CSV me save karo
df.to_csv("output.csv", index=False)

print("✅ PDF data extracted successfully and saved to output.csv")
