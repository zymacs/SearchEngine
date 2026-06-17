import sys
from pathlib import Path
import json

from tokenizer import tokenize
import config

def update_cache(updated_cache):
    """
    update dict & write to json file
    Structure
    cache {
      term: {
      Location:[matches], Location:[]
    }
    }
    """
    
    with open(config.index_file, 'w') as f:
        json.dump(updated_cache,f, indent=4)

def load_cache():
    """
    load cache from json
    """
    with open(config.index_file, 'r') as f:
        return json.loads(f.read())


old_entries = load_cache()

def get_all_docs(root_path):
    regular_files = list(Path(root_path).glob(f'**/*{config.target_extension}'))
    return regular_files


def update_entry(entry, npath, query):
    entry[npath] = []
    regular_files_at_path = get_all_docs(npath)
    for rfile in regular_files_at_path:
        if query.lower() in rfile.stem.lower():
            entry[npath].append(rfile.name)
    update_cache(old_entries)
    return entry

def get_matches(query, target_path=str(Path(config.target_dir).absolute())):
    """
    Recursively search for matching file name from all file names
    """
    global old_entries
    old_entries = load_cache()
    
    if query in old_entries.keys():
        if target_path in old_entries[query].keys():
            return old_entries[query][target_path]
    else:
        old_entries[query] = {}
    updated_entry =  update_entry(old_entries[query], target_path, query)
    return updated_entry[target_path]
    


def init_index():
    rfiles = get_all_docs(config.target_dir)
    rnames = [r.stem for r in rfiles]
    tokens = tokenize(rnames)
    for token in tokens:
        get_matches(token)



if __name__ == '__main__':
    #init_index()
    matches = get_matches(config.test_query) if len(sys.argv) < 2 else get_matches(sys.argv[1])
    print(matches)
