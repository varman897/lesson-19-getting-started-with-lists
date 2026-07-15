def match_words(words):
    ctr=0
    lst=[]
    for word in words:
        if len(word)>0 and word[0]==word[-1]:
            ctr+=1
            lst.append(word)

    print("List of words with first and last charater same\n",lst)
    return ctr
count=match_words(['abc','cfc','zyz','aba','1221'])
print("number of words having the the first and last charater same:",count)