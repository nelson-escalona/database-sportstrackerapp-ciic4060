import os
os.environ["CUDA_VISIBLE_DEVICES"] = ""

import jsonlines
from langchain_text_splitters import RecursiveCharacterTextSplitter, SentenceTransformersTokenTextSplitter
from dao.dao import ChatBotDAO
from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("all-mpnet-base-v2", device='cpu')

# Load the JSONL file
exercises = []
with jsonlines.open("./exercise_documents.jsonl") as reader:
    for obj in reader:
        exercises.append(obj)

# Initialize DAO
chatbotDAO = ChatBotDAO(local=False)

for ex in exercises:
    exercise_id = ex["id"]
    text = ex["text"]

    print("First page of Document *************************")
    print(text)
    print("END Document *****************************\n\n")

    # Character splitter
    character_splitter = RecursiveCharacterTextSplitter(
        separators=["\n", ". ", " ", ""],
        chunk_size=300,
        chunk_overlap=50,
        length_function=len,
        is_separator_regex=False
    )
    character_split_texts = character_splitter.split_text(text)

    print("See SPLIT 10 *************")
    if len(character_split_texts) > 10:
        print(character_split_texts[10])
    else:
        print("Less than 10 splits available.")
    print("END SPLIT 10 *************\n\n")
    print(f"\nTotal chunks: {len(character_split_texts)}")

    print("DEBUG - see All Splits*************")
    [print(t) for t in character_split_texts]
    print()
    print("DEBUG End All Splits*************")

    # Token splitter
    token_splitter = SentenceTransformersTokenTextSplitter(chunk_overlap=50, tokens_per_chunk=300)

    token_split_texts = []
    for text in character_split_texts:
        token_split_texts += token_splitter.split_text(text)

    print("All Token Split *************")
    i = 0
    for t in token_split_texts:
        print(i, " ", t)
        i = i + 1
    print("End AllToken Split *************\n\n")
    print(f"\nTotal Splitted chunks: {len(token_split_texts)}\n\n")

    # Insert into database
    i = 0
    for t in token_split_texts:
        emb = model.encode(t)
        print(i, " ", t)
        i = i + 1
        chatbotDAO.insertFragment(exercise_id, t, emb.tolist())

    print("Done Exercise: " + exercise_id)
