import string
# Imports Python's built-in string module to access punctuation characters for removal

def load_and_clean(filepath):
    # Opens the file in read mode with UTF-8 encoding to handle special characters
    with open(filepath, 'r', encoding='utf-8') as f:
        text = f.read().lower()  # Reads all text and converts to lowercase so "Programming" == "programming"
    text = text.translate(str.maketrans('', '', string.punctuation))  # Removes all punctuation (commas, full stops, etc.)
    return text.split()  # Splits the cleaned text into a list of individual words and returns it

def load_essays():
    words1 = load_and_clean('essay1.txt')  # Loads and cleans essay 1, stores as a list of words
    words2 = load_and_clean('essay2.txt')  # Loads and cleans essay 2, stores as a list of words
    print(f"\n[Essays loaded] Essay 1: {len(words1)} words | Essay 2: {len(words2)} words")  # Prints word count of each essay
    return words1, words2  # Returns both word lists for use in other functions

def find_common_words(words1, words2):
    freq1 = {}  # Empty dictionary to store word frequencies for essay 1
    for word in words1:
        freq1[word] = freq1.get(word, 0) + 1  # Counts how many times each word appears in essay 1

    freq2 = {}  # Empty dictionary to store word frequencies for essay 2
    for word in words2:
        freq2[word] = freq2.get(word, 0) + 1  # Counts how many times each word appears in essay 2

    common = []  # Empty list to store words that appear in both essays
    for word in freq1:
        if word in freq2:
            common.append(word)  # If a word from essay 1 also exists in essay 2, add it to the common list

    print(f"\n[Common Words] Found {len(common)} words in both essays.\n")  # Prints total number of common words
    for word in common:
        print(f"  '{word}' → Essay 1: {freq1[word]}x  |  Essay 2: {freq2[word]}x")  # Prints each common word with its count in each essay

    return freq1, freq2, common  # Returns both frequency dictionaries and the common words list

def search_word(freq1, freq2):
    word = input("\n[Search] Enter a word to search: ").strip().lower()  # Asks user for a word, removes spaces and converts to lowercase

    count1 = freq1.get(word, 0)  # Looks up how many times the word appears in essay 1, returns 0 if not found
    count2 = freq2.get(word, 0)  # Looks up how many times the word appears in essay 2, returns 0 if not found

    if count1 == 0 and count2 == 0:
        print(f"  Result: False — '{word}' not found in either essay.")
        return False  # If word not found in either essay, prints False and exits the function

    print(f"  '{word}' → Essay 1: {count1}x  |  Essay 2: {count2}x")
    return True  # If found, prints the count from each essay and returns True

def calculate_plagiarism(words1, words2):
    set1 = set(words1)  # Converts essay 1 word list into a set (unique words only, no duplicates)
    set2 = set(words2)  # Converts essay 2 word list into a set (unique words only, no duplicates)

    intersection = set1 & set2  # & operator finds words that appear in BOTH essays
    union = set1 | set2  # | operator finds ALL unique words across both essays combined

    if len(union) == 0:
        print("  Cannot calculate — essays are empty.")
        return  # Stops the function if both essays are empty

    percentage = (len(intersection) / len(union)) * 100  # Formula: plagiarism% = (intersection / union) x 100
    print(f"\n[Plagiarism Report]")
    print(f"  Common unique words (intersection): {len(intersection)}")
    print(f"  Total unique words (union):         {len(union)}")
    print(f"  Plagiarism percentage:              {percentage:.2f}%")  # Prints the full plagiarism report

    if percentage >= 50:
        print("  VERDICT: PLAGIARISM DETECTED")  # 50% or above means plagiarism is detected
    else:
        print("  VERDICT: No significant plagiarism found")  # Below 50% means no plagiarism

def main():
    print("=" * 50)
    print("       PLAGIARISM DETECTOR")
    print("=" * 50)  # Prints a header when the program starts

    try:
        words1, words2 = load_essays()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Make sure essay1.txt and essay2.txt are in the same folder.")
        return  # If a file is missing, catches the error and prints a helpful message instead of crashing

    freq1, freq2, common = find_common_words(words1, words2)  # Finds and prints all common words
    search_word(freq1, freq2)  # Asks the user to search for a specific word
    calculate_plagiarism(words1, words2)  # Calculates and prints the plagiarism percentage and verdict

if __name__ == "__main__":
    main()  # Runs the program only when executed directly, not when imported into another file
