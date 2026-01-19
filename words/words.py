from words.wordDict import words as wd

def findMean(word):
    return wd[word]

def addNewWord(key, mean):
    wd[key] = mean

def printDict():
    print(wd)
    
def wordsCounter(sentence):
    pass