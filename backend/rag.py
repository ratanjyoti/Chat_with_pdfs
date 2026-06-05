import os

from PyPDF2 import PdfReader

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

from langchain_google_genai import GoogleGenerativeAIEmbeddings

# Replace your old HuggingFaceEmbeddings() setup with this line:


GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY not found in environment. "
        "Please set GOOGLE_API_KEY in your .env file."
    )


def extract_text_from_pdf(pdf_path):

    text = ""

    pdf_reader = PdfReader(pdf_path)

    for page in pdf_reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


def split_text(text):

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_text(text)

    return chunks


def create_vector_store(chunks):

    embeddings = GoogleGenerativeAIEmbeddings(model="embedding-001", api_key=GOOGLE_API_KEY)

    vector_store = FAISS.from_texts(
        chunks,
        embedding=embeddings
    )

    faiss_path = os.path.join(
        os.path.dirname(__file__),
        "faiss_index"
    )

    vector_store.save_local(faiss_path)

    return vector_store