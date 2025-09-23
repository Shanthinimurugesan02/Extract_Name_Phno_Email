# ---------------------------
# Local PR File Extension Helper (for testing)
# ---------------------------
def get_pr_file_extensions_local(file_list=None):
    """
    Instead of calling GitHub API, provide a list of filenames to test extension parsing.
    Example: file_list = ["user_validation_partial.rb", "data.sql", "script.py"]
    Returns: [{"filename": ..., "extension": ...}, ...]
    """
    if file_list is None:
        file_list = []

    extensions = []
    for filename in file_list:
        # Split extension correctly, handle filenames with no extension
        ext = filename.split(".")[-1] if "." in filename else "unknown"
        extensions.append({"filename": filename, "extension": ext})

    return extensions


# -------------------
# Sample test
test_files = [
    "user_validation_partial.rb",
    "data_processing.py",
    "migration.sql",
    "README",            # no extension
    "archive.tar.gz"     # multiple dots, should get 'gz'
]

exts = get_pr_file_extensions_local(test_files)
for e in exts:
    print(e)
