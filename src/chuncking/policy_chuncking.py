import re
from ingestion.pdf_loader import load_policy_pdf
from langchain_text_splitters import RecursiveCharacterTextSplitter

#Newer version of the chunking function, with smaller chunks (size: chunk per policy):

def chunk_policy_text(file_path):

    text = load_policy_pdf(file_path)

    pattern = r"(Policy\s+\d+.*?)(?=Policy\s+\d+|$)"

    chunks = re.findall(
        pattern,
        text,
        re.DOTALL
    )

    return [chunk.strip() for chunk in chunks]





#Inaccurate version (large chunks (size 2 or 3)):
# def chunk_policy_text(file_path):
#     text = load_policy_pdf(file_path)

#     splitter = RecursiveCharacterTextSplitter(
#         chunk_size=1000,
#         chunk_overlap=200
#     )

#     return splitter.split_text(text)