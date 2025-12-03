#anagram
word1 = input("eneter your word")
word2 = input("enter your next word")

def check(word1,word2):
    if sorted(word1)== sorted(word2):
        print("yes")
    else :
        print("is not anagram")

check(word1,word2)
