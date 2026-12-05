import sys

def stats(text):  #Reads your text and counts everything — words, characters, vowels, consonants — and finds the word that appears most often. If no word repeats, it says "NO one". 
    text = str(text)
    
    charac = len(text) # characters
    
    separated_text = text.split()
    
    words_count = len(separated_text) #words
    
    
    vowels = 0 # vowels
    consonants = 0 # consonants
    letters = text.upper()
    for letter in letters: 
        if letter in ['A','E','I','O','U']:
            vowels += 1
        elif letter in ['B', 'C', 'D', 'F', 'G', 'H', 'J'
                      , 'K', 'L', 'M', 'N', 'Ñ', 'P', 'Q',
                        'R', 'S', 'T', 'V', 'W', 'X', 'Y', 'Z']:
            consonants += 1
        else:
            continue
    
    most_repeated_word = 'No one'
    for i in separated_text:   
        word = separated_text.count(i)
        if separated_text.count(most_repeated_word) < word and word > 1:
            most_repeated_word = i
        else:
            continue   
    result = f"Total Words: {words_count}\nTotal Characteres: {charac}\nTotal Vowels: {vowels}\nTotal Consonants: {consonants}\nMost repeated word: '{most_repeated_word}' with {separated_text.count(most_repeated_word)} times."
    return result


def remove_vowels(text): #Returns the text without vowels
    text = str(text)
    text_without_vowels = []
    for letter in text:
        if letter not in ['a','e','i','o','u','A','E','I','O','U']:
            text_without_vowels.append(letter)
        else:
            continue
    result = ''.join(text_without_vowels)
    return result


def uppercase(text):  #Returns the text in UPPERCASE
    text = str(text)
    text = text.upper()
    result = text
    return result


def lowercase(text):  #Returns the text in lowercase
    text = str(text)
    text = text.lower()
    result = text
    return result


def invert(text): #Returns the the text inverted
    text = str(text)
    text = text.split()
    text = text[::-1]
    text = " ".join(text)
    result = text
    return result
    

def replace(text): #Replaces all the words in the text that match with the user input
    word = sys.argv[3]
    replace_word = sys.argv[4]
    text = str(text)
    text = text.split()
    for index, i in enumerate(text):
        if i == word:
            text[index] = replace_word
        else:
            continue
    text = " ".join(text)
    result = text
    return result
    
    
def save(save_text, file_path): #Saves the new text in the users file
    with open(file_path, 'a') as f:
        f.write(save_text)
    print("Output saved correctly in document!")

def man():
    print('''MANUAL OF USAGE:
          
python text_analyzer.py <file> --stats
python text_analyzer.py <file> --remove_vowels
python text_analyzer.py <file> --uppercase
python text_analyzer.py <file> --lowercase
python text_analyzer.py <file> --invert
python text_analyzer.py <file> --replace <word> <replacement>
python text_analyzer.py <file> <any_mode> --save   ← append result to file\n''')

try:
    user_text = sys.argv[1]
    mode = sys.argv[2]
    with open(user_text, 'r') as text_usr:  #Opens the user file
        text = text_usr.read()

    if len(sys.argv) >= 3:
        result = None
    
        if mode == '--stats':
            result = stats(text)
    
        elif mode == '--remove_vowels':
            result = remove_vowels(text)
    
        elif mode == '--uppercase':
            result = uppercase(text)
    
        elif mode == '--lowercase':
            result = lowercase(text)

        elif mode == '--invert':
            result = invert(text)
    
        elif mode == '--replace':
            if len(sys.argv) < 5:
                man()
            else:
                result = replace(text)
        else:
            man()

        if result:  
            print(f"RESULT:\n\n{result.strip()}\n")  
            if '--save' in sys.argv:
                save(result, user_text)
except:
    man()















            
        
    

    
