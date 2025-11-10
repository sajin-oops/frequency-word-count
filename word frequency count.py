from collections import Counter
import string
def count_word_frequency(text):
    translator = str.maketrans('','',string.punctuation)
    cleaned_text = text.translate(translator).lower()
    words = cleaned_text.split()
    return Counter(words)
para = """Hello there my name is sajin. today im going to meta as a 2nd day
i feel happy and humble that god gave a job in this company i feel the blessing in the air
while entering the food space haha sajin is happy haha haha this meta company is awesome to be honest 
im not lying to you guys its really worth a lot
"""
result = count_word_frequency(para)

'''
Counter({'is': 3, 'to': 3, 'a': 3, 'the': 3, 'haha': 3, 'sajin': 2, 'im': 2, 'meta': 2, 'i': 2, 'feel': 2, 'happy': 2, 
'in': 2, 'this': 2, 'company': 2, 'hello': 1, 'there': 1, 'my': 1, 'name': 1, 'today': 1, 'going': 1, 'as': 1, '2nd': 1, 
'day': 1, 'and': 1, 'humble': 1, 'that': 1, 'god': 1, 'gave': 1, 'job': 1, 'blessing': 1, 'air': 1, 'while': 1, 'entering': 1,
 'food': 1, 'space': 1, 'awesome': 1, 'be': 1, 'honest': 1, 'not': 1, 'lying': 1, 'you': 1, 'guys': 1, 'its': 1, 'really': 1, 'worth': 1, 'lot': 1})


'''
print(result)
print(type(result))
