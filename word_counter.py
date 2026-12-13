import os
import string 

def analyze_text_file():
    print("\n---File-Base Word Counter---")
    file_path = input( "Ente the path to you .txt file(e.g.,....)").strip()

    if not os.path.isfile(file_path):
        print(f"Error: File'{file_path}' not found.\n")
        return

    try:
        with open(file_path, "r", encoding= "utf-8") as file:
            content = file.read()

    except Exception as error:
        print(f"could not read file {error}\n")
        return

    if not content.strip():
        print("The file is empty, No words to analyze. \n ")
        return

    translator= str.maketrans("","", string.punctuation)
    cleaned_text = content.lower().translate(translator)
    words = cleaned_text.split()


    word_freq = {}
    for word in words :
        word_freq[word] = word_freq.get(word,0)+1 


    sorted_words = sorted(word_freq.items(), key=lambda item: item[1], reverse= True)


    print("\n--- Analysis Result---")
    print(f"Total Words : {len(words)}")
    print(f"Unique words : {len(word_freq)}")
    print("\nTop 10 Most Frequent Words:")
    print("-"* 30)

    for word, count in sorted_words[:10]:
        print(f"{word:<20}:{count}")

    print ("-",*30+"\n")
