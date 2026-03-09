import locale
from sys import argv
locale.setlocale(locale.LC_ALL, "en_US")
f_in = open(argv[1],"r")
f_out = open(argv[2],"w")
f_out.write(f"Statistics about {argv[1]:7}:\n")

#find number of sentences
a="".join(f_in.readlines())
a=a.lower()
#find number of sentences
import re
def num_of_sent(text):
    number_of_sentences=0
    text=text.replace("...",".")
    for i in text:
        if i in ".!?":#number of sentences =number of ".!?"
            number_of_sentences+=1
    return number_of_sentences

#find word list
def list_of_word(text):
    world_list=[]
    for char in text.split():
        text1=char.strip(".,:;!?%&/)([]{}<>+$[\]{|}")
        world_list.append(text1)
    return world_list

#find number of words
def number_of_words(text):
    count=0
    for i in list_of_word(text):
        count+=1
    return count
number_of_words(a)
f_out.write(f"{'#Words':24}: {number_of_words(a)}\n")
#write number of sentences
f_out.write(f"{'#Sentences':24}: {num_of_sent(a)}\n")
#find average number of words per sentence
average_number=(number_of_words(a)/num_of_sent(a))
f_out.write(f"{'#Words/#Sentences':24}: {average_number:.2f}\n")
#find number of characters
def num_of_char(text):
    return len(text)
num_of_char(a)
f_out.write(f"{'#Characters':24}: {num_of_char(a)}\n")
#find number of characters(just words)
def number_of_char_w(text):
    letter=0
    for i in list_of_word(text):
        if not i in "0123456789":#just letters
            letter+=len(i)
    return letter
f_out.write(f"{'#Characters (Just Words)':24}: {number_of_char_w(a)}\n")
#find longest word
def longest_w(text):
    longest_word=max(list_of_word(text),key=lambda x:len(x))
    longest_words=[]
    for i in list_of_word(text):
        if len(i)==len(longest_word):#if length of the word equal to length of the longest word,append word.
            longest_words.append(i)
    longest_words=list(set(longest_words))#if there is more than one same word,take only one.
    return sorted(longest_words)

#find shortest word
def shortest_w(text):
    shortest_word=min(list_of_word(text),key=lambda x:len(x))
    shortest_words=[]
    for y in list_of_word(text):
        if len(y)==len(shortest_word):#if length of the word equal to length of the longest word,append word.
            shortest_words.append(y)
    shortest_words=list(set(shortest_words))#if there is more than one same word,take only one.
    return sorted(shortest_words)
#find frequencies of longest/shortest words
def freq_of_s_l_words(text):#frequency of the shortest/longest word
    freq = dict()
    for word in list_of_word(a):
        if word in freq:
            freq[word] += 1 / number_of_words(a)  # increase frequency if the word is in the dictionary
        else:
            freq[word] = 1 / number_of_words(a)  # if the word is not in the library,set its frequency to 1 divided by the number of words.
    return freq[text]

#write shortest word
def r_shortest_w(text):
    count=0
    for j in shortest_w(text):
        count+=1
    if count>1:#if there is more than one shortest words
        f_out.write(f"{'The Shortest Words':24}:\n")
        for j in shortest_w(text):
            f_out.write(f"{j:24} ({freq_of_s_l_words(j):.4f})\n")
    elif count == 1:#if there is only one shortest word
        for j in shortest_w(text):
            f_out.write(f"{'The Shortest Word':24}: {j:24} ({freq_of_s_l_words(j):.4f})\n")

#write longest word
def r_longest_w(text):
    count=0
    for j in longest_w(text):
        count+=1
    if count>1:#if there is more than one longest words
        f_out.write(f"{'The Longest Words':24}:\n")
        for j in longest_w(text):
            f_out.write(f"{j:24} ({freq_of_s_l_words(j):.4f})\n")
    elif count == 1:#if there is only one longest word
        for j in longest_w(text):
            f_out.write(f"{'The Longest Word':24}: {j:24} ({freq_of_s_l_words(j):.4f})\n")

#find frequencies of words
def frequency(text):
    freq=dict()
    for word in list_of_word(text):
        if word in freq:
            freq[word]+=1/number_of_words(text)#increase frequency if the word is in the dictionary
        else:
            freq[word]=1/number_of_words(text)#if the word is not in the library,set its frequency to 1 divided by the number of words.
    sort_by_v=(sorted(freq.items(),key=lambda x:(-x[1],x[0])))#sort the frequencies of words alphabetically and in descending order.
    f_out.write(f"{'Words and Frequencies':24}:\n")
    for x,(key,value) in enumerate(sort_by_v):
        if x==len(sort_by_v)-1:#if the line number is one less than the length of the dictionary,end without adding a line.
            f_out.write(f"{key:24}: {value:.4f}")
        else:#move the new line after each line
            f_out.write(f"{key:24}: {value:.4f}\n")

def main():
    f_out = open(argv[2], "w")
    f_out.write(f"Statistics about {argv[1]:7}:\n")
    f_out.write(f"{'#Words':24}: {number_of_words(a)}\n")
    f_out.write(f"{'#Sentences':24}: {num_of_sent(a)}\n")
    f_out.write(f"{'#Words/#Sentences':24}: {average_number:.2f}\n")
    f_out.write(f"{'#Characters':24}: {num_of_char(a)}\n")
    f_out.write(f"{'#Characters (Just Words)':24}: {number_of_char_w(a)}\n")
    r_shortest_w(a)
    r_longest_w(a)
    frequency(a)

if __name__ == "__main__":
    main()
