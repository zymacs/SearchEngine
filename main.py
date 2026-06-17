from pathlib import Path
from tokenizer import tokenize
import config



def get_all_docs():
    root_path = Path(config.target_dir)
    regular_files = list(root_path.glob(f'**/*{config.target_extension}'))
    return regular_files


def get_match(query):
    """
    Recursively search for matching file name from all file names
    """
    regular_files = get_all_docs()
    matches = []
    for rfile in regular_files:
        if query.lower() in rfile.stem.lower():
            matches.append(rfile)
    for match_file in matches:
        print(match_file)



if __name__ == '__main__':
    get_match(config.test_query)
