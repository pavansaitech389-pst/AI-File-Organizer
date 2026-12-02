files = ["photo.jpg", "notes.pdf", "video.mp4", "song.mp3"]

for file in files:
    if file.endswith(".jpg"):
        print(f"Photo {file} -> Photos Folder")
    elif file.endswith(".pdf"):
        print(f"PDF {file} -> Documents Folder")
    elif file.endswith(".mp4"):
        print(f"Video {file} -> Videos Folder")
    else:
        print(f"{file} - Checked")

print("Automation Complete! ✅")