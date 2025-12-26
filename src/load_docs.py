import os

def load_policy_documents(folder_path):
    texts = []

    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(folder_path, filename)
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()

            texts.append({
                "source": filename,
                "text": text
            })

    return texts

