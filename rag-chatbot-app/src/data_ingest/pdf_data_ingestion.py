import pdfplumber

class PDFExtractor:
    def extract_text_from_pdf(pdf_path: str) -> str:
        """
        Extracts all text from a PDF file using pdfplumber.

        Args:
        pdf_path (str): Path to the PDF file.
    
        Returns:
            str: Extracted text from the entire document.
        """
        all_text = []
    
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages, start=1):
                text = page.extract_text()
                if text:
                    all_text.append(text)
                else:
                    print(f"No extractable text found on page {page_num}")
        
        return "\n".join(all_text)


# pdf_file = r"C:\Users\aakan\OneDrive\Desktop\RAG Chatbot\rag-chatbot-app\Testing data\AI PDF for testing.pdf"
# text = PDFExtractor.extract_text_from_pdf(pdf_file)

# print("Extracted text:")
# print(text[:1000])  # print first 1000 chars to preview
