import os
import uuid

UPLOAD_FOLDER = os.path.join("uploads", "images")

# Create the folder only if it doesn't already exist
if not os.path.isdir(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


def save_uploaded_file(uploaded_file):
    if uploaded_file is None:
        return ""

    extension = uploaded_file.name.split(".")[-1]
    filename = f"{uuid.uuid4()}.{extension}"

    file_path = os.path.join(UPLOAD_FOLDER, filename)

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path