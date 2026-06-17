
"""
split names to create tokens
remove stop words and punctuation
return tokens
"""

stop_words = ''

def split_word(word):
    if '.' in word:
        return word.split('.')
    elif '_' in word:
        return word.split('_')
    else:
        return word.split(' ')

def tokenize(text_corpus):
    all_tokens = []
    for word in text_corpus:
        tokens = split_word(word)
        #print(tokens)
        all_tokens.extend(tokens)
    return all_tokens
