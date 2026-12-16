project = "Architecture Documentation"
author = "Your Team"

extensions = ["myst_parser", "sphinxcontrib.spelling"]

source_suffix = {".md": "markdown"}
myst_heading_anchors = 3

html_theme = "furo"
html_static_path = ["_static"]

exclude_patterns = ["_build"]

spelling_lang = "en_GB"
spelling_word_list_filename = "spelling_wordlist.txt"
