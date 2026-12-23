import plural

# show what an example folder holds, get_text is in the module plural
file_text = plural.get_text(count=1, one="file", many="files")
folder_text = plural.get_text(count=3, one="folder", many="folders")
print(f"{file_text}, {folder_text}")
