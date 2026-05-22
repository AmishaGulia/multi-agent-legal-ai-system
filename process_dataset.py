# import os

# from langchain_core.documents import Document

# from langchain_text_splitters import (
#     RecursiveCharacterTextSplitter
# )

# from langchain_community.document_loaders import (
#     PyPDFLoader
# )

# from langchain_huggingface import (
#     HuggingFaceEmbeddings
# )

# from langchain_community.vectorstores import FAISS


# # =====================================================
# # DATASET PATH
# # =====================================================



# DATASET_FOLDER = "/home/amisha/Multi-Agent_Legal_Strategy_System/data/supreme_court_judgments"


# # =====================================================
# # DEBUG INFO
# # =====================================================

# print("\n===================================")
# print("DATASET DEBUG INFO")
# print("===================================")

# print("\nCurrent Working Directory:")
# print(os.getcwd())

# print("\nDataset Folder:")
# print(DATASET_FOLDER)

# print("\nFolder Exists:")
# print(os.path.exists(DATASET_FOLDER))


# # =====================================================
# # STORE DOCUMENTS
# # =====================================================

# documents = []


# # =====================================================
# # FIND ALL PDFs RECURSIVELY
# # =====================================================

# pdf_files = []

# if os.path.exists(DATASET_FOLDER):

#     for root, dirs, files in os.walk(DATASET_FOLDER):

#         for file in files:

#             if file.lower().endswith(".pdf"):

#                 full_path = os.path.join(root, file)

#                 pdf_files.append(full_path)

# else:

#     print("\nERROR:")
#     print("Dataset folder does not exist.")

#     exit()


# print(f"\nFound {len(pdf_files)} PDF files")


# # =====================================================
# # STOP IF NO PDFs FOUND
# # =====================================================

# if len(pdf_files) == 0:

#     print("\nERROR:")
#     print("No PDF files found.")

#     print("\nPlease check your dataset path.")

#     exit()


# # =====================================================
# # LOAD PDFs
# # =====================================================

# for pdf_path in pdf_files:

#     try:

#         print(f"\nProcessing PDF:")
#         print(pdf_path)

#         loader = PyPDFLoader(pdf_path)

#         pages = loader.load()

#         # =========================================
#         # COMBINE ALL PAGES
#         # =========================================

#         full_text = "\n".join(
#             [page.page_content for page in pages]
#         )

#         # # Skip nearly empty PDFs
#         # if len(full_text.strip()) < 100:

#         #     print("Skipped empty PDF")

#         #     continue

#         # # =========================================
#         # # EXTRACT METADATA
#         # # =========================================

#         # # Example:
#         # # A_K_Gopalan_vs_State_Of_Madras.pdf

#         # case_name = os.path.basename(pdf_path)

#         # case_name = case_name.replace(".pdf", "")

#         # # Example folder:
#         # # .../1950/case.pdf

#         # year = pdf_path.split("/")[-2]

#         # # =========================================
#         # # CREATE DOCUMENT
#         # # =========================================

#         # doc = Document(
#         #     page_content=full_text,
#         #     metadata={
#         #         "case_name": case_name,
#         #         "year": year,
#         #         "source_file": pdf_path
#         #     }
#         # )

#         # documents.append(doc)
#         # =========================================
# # EXTRACT METADATA
# # =========================================

#         case_name = os.path.basename(pdf_path)

#         case_name = case_name.replace(".pdf", "")

#         year = pdf_path.split("/")[-2]

# # =========================================
# # PROCESS PAGE BY PAGE
# # =========================================

#         for page in pages:

#          text = page.page_content.strip()

#          # Skip empty pages
#         if len(text) < 50:
#           continue
 
#     # Add metadata to each page
#           page.metadata.update({
#                "case_name": case_name,
#                "year": year,
#                "source_file": pdf_path
#              })

#     documents.append(page)

#      except Exception as e:

#         print("\nERROR PROCESSING PDF:")
#         print(pdf_path)

#         print("\nERROR:")
#         print(e)


# print("\n===================================")
# print("DOCUMENT CREATION COMPLETE")
# print("===================================")

# print(f"\nTotal documents created: {len(documents)}")


# # =====================================================
# # CHUNKING
# # =====================================================

# splitter = RecursiveCharacterTextSplitter(
#     chunk_size=1500,
#     chunk_overlap=100
# )

# chunks = splitter.split_documents(documents)

# print(f"\nTotal chunks created: {len(chunks)}")


# # =====================================================
# # STOP IF NO CHUNKS
# # =====================================================

# if len(chunks) == 0:

#     print("\nERROR:")
#     print("No chunks created.")

#     print("\nPossible reasons:")
#     print("- PDFs are empty")
#     print("- Text extraction failed")
#     print("- Wrong dataset path")

#     exit()


# # =====================================================
# # LOAD EMBEDDING MODEL
# # =====================================================

# # print("\nLoading embedding model...")

# # embedding_model = HuggingFaceEmbeddings(
# #     model_name="BAAI/bge-small-en-v1.5"
# # )
# embedding_model = HuggingFaceEmbeddings(
#     model_name="BAAI/bge-small-en-v1.5",
#     model_kwargs={
#         "device": "cpu"
#     },
#     encode_kwargs={
#         "batch_size": 64,
#         "normalize_embeddings": True
#     }
# )

# print("\nEmbedding model loaded")


# # =====================================================
# # CREATE FAISS VECTOR DATABASE
# # =====================================================

# print("\nCreating FAISS vector database...")

# vector_db = FAISS.from_documents(
#     chunks,
#     embedding_model
# )

# print("\nFAISS vector database created")



# # =====================================================
# # SAVE VECTOR DATABASE
# # =====================================================

# SAVE_PATH = "faiss_index"

# vector_db.save_local(SAVE_PATH)

# print(f"\nFAISS index saved at: {SAVE_PATH}")


# # =====================================================
# # TEST RETRIEVAL
# # =====================================================

# print("\n===================================")
# print("TEST RETRIEVAL")
# print("===================================")

# query = "employee terminated without notice"

# results = vector_db.similarity_search(
#     query,
#     k=3
# )

# for i, doc in enumerate(results):

#     print(f"\n========== RESULT {i+1} ==========\n")

#     print("CASE NAME:")
#     print(doc.metadata.get("case_name"))

#     print("\nYEAR:")
#     print(doc.metadata.get("year"))

#     print("\nCONTENT PREVIEW:\n")

#     print(doc.page_content[:1000])

#     print("\nSOURCE FILE:")
#     print(doc.metadata.get("source_file"))
import os

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain_community.document_loaders import (
    PyPDFLoader
)

from langchain_huggingface import (
    HuggingFaceEmbeddings
)

from langchain_community.vectorstores import FAISS


# =====================================================
# DATASET PATH
# =====================================================

DATASET_FOLDER = "/home/amisha/Multi-Agent_Legal_Strategy_System/data/supreme_court_judgments"


# =====================================================
# DEBUG INFO
# =====================================================

print("\n===================================")
print("DATASET DEBUG INFO")
print("===================================")

print("\nCurrent Working Directory:")
print(os.getcwd())

print("\nDataset Folder:")
print(DATASET_FOLDER)

print("\nFolder Exists:")
print(os.path.exists(DATASET_FOLDER))


# =====================================================
# STORE DOCUMENTS
# =====================================================

documents = []


# =====================================================
# FIND ALL PDFs RECURSIVELY
# =====================================================

pdf_files = []

if os.path.exists(DATASET_FOLDER):

    for root, dirs, files in os.walk(DATASET_FOLDER):

        for file in files:

            if file.lower().endswith(".pdf"):

                full_path = os.path.join(root, file)

                pdf_files.append(full_path)

else:

    print("\nERROR:")
    print("Dataset folder does not exist.")
    exit()


print(f"\nFound {len(pdf_files)} PDF files")


# =====================================================
# STOP IF NO PDFs FOUND
# =====================================================

if len(pdf_files) == 0:

    print("\nERROR:")
    print("No PDF files found.")
    print("\nPlease check your dataset path.")

    exit()


# =====================================================
# LOAD PDFs
# =====================================================

for pdf_path in pdf_files:

    try:

        print("\n===================================")
        print(f"Processing PDF:")
        print(pdf_path)

        # =========================================
        # LOAD PDF
        # =========================================

        loader = PyPDFLoader(pdf_path)

        pages = loader.load()

        # Skip extremely large PDFs (optional)
        if len(pages) > 300:

            print("Skipped very large PDF")

            continue

        # =========================================
        # EXTRACT METADATA
        # =========================================

        case_name = os.path.basename(pdf_path)

        case_name = case_name.replace(".pdf", "")

        year = pdf_path.split("/")[-2]

        # =========================================
        # PROCESS PAGE BY PAGE
        # =========================================

        valid_pages = 0

        for page in pages:

            text = page.page_content.strip()

            # Skip empty pages
            if len(text) < 50:
                continue

            # Add metadata
            page.metadata.update({
                "case_name": case_name,
                "year": year,
                "source_file": pdf_path
            })

            documents.append(page)

            valid_pages += 1

        print(f"Valid pages added: {valid_pages}")

    except Exception as e:

        print("\nERROR PROCESSING PDF:")
        print(pdf_path)

        print("\nERROR:")
        print(e)


# =====================================================
# DOCUMENT SUMMARY
# =====================================================

print("\n===================================")
print("DOCUMENT CREATION COMPLETE")
print("===================================")

print(f"\nTotal documents created: {len(documents)}")


# =====================================================
# STOP IF NO DOCUMENTS
# =====================================================

if len(documents) == 0:

    print("\nERROR:")
    print("No valid documents created.")

    exit()


# =====================================================
# CHUNKING
# =====================================================

print("\nCreating chunks...")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1500,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

print(f"\nTotal chunks created: {len(chunks)}")


# =====================================================
# STOP IF NO CHUNKS
# =====================================================

if len(chunks) == 0:

    print("\nERROR:")
    print("No chunks created.")

    print("\nPossible reasons:")
    print("- PDFs are empty")
    print("- Text extraction failed")
    print("- Wrong dataset path")

    exit()


# =====================================================
# LOAD EMBEDDING MODEL
# =====================================================

print("\nLoading embedding model...")

embedding_model = HuggingFaceEmbeddings(

    # Faster CPU embedding model
    model_name="sentence-transformers/all-MiniLM-L6-v2",

    model_kwargs={
        "device": "cpu"
    },

    encode_kwargs={
        "batch_size": 64,
        #"batch_size":16,
        "normalize_embeddings": True
    }
)

print("\nEmbedding model loaded")


# =====================================================
# CREATE FAISS VECTOR DATABASE
# =====================================================

print("\n===================================")
print("CREATING FAISS VECTOR DATABASE")
print("===================================")

BATCH_SIZE = 2000

vector_db = None

for i in range(0, len(chunks), BATCH_SIZE):

    batch = chunks[i:i + BATCH_SIZE]

    print(f"\nProcessing batch {i} to {i + len(batch)}")

    if vector_db is None:

        vector_db = FAISS.from_documents(
            batch,
            embedding_model
        )

    else:

        temp_db = FAISS.from_documents(
            batch,
            embedding_model
        )

        vector_db.merge_from(temp_db)

print("\nFAISS vector database created")


# =====================================================
# SAVE VECTOR DATABASE
# =====================================================

SAVE_PATH = "faiss_index"

vector_db.save_local(SAVE_PATH)

print(f"\nFAISS index saved at: {SAVE_PATH}")


# =====================================================
# TEST RETRIEVAL
# =====================================================

print("\n===================================")
print("TEST RETRIEVAL")
print("===================================")

query = "employee terminated without notice"

results = vector_db.similarity_search(
    query,
    k=3
)

for i, doc in enumerate(results):

    print(f"\n========== RESULT {i+1} ==========\n")

    print("CASE NAME:")
    print(doc.metadata.get("case_name"))

    print("\nYEAR:")
    print(doc.metadata.get("year"))

    print("\nCONTENT PREVIEW:\n")

    print(doc.page_content[:1000])

    print("\nSOURCE FILE:")
    print(doc.metadata.get("source_file"))