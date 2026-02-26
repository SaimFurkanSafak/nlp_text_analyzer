import sys
import locale

# Set locale to 'en_US' for proper handling of locale-specific operations
locale.setlocale(locale.LC_ALL, 'en_US')

# The main logic of the program is getting a split and stripped version -
# of the input text as "MyContent" and getting results by various loops and functions

def main():
    def cleaned_from_punc():
        # Function to clean up punctuation from the split text
        for word in split_text:
            # to prevent character count issues, strip punctuation marks from words
            clean_text.append(word.strip(punctuation_marks))

    # Function to count the number of words in the cleaned text
    def count_words():
        return len(clean_text)

    def count_sentences():
        sentence_end = "?!." # counting based on punctuation marks
        num_of_sentences = 0
        i = 0
        while i < len(MyContent):
            if MyContent[i:i + 3] == "...": # if sentence ends with "..."
                num_of_sentences += 1 # it will be considered as one sentence
                i += 3
            elif MyContent[i] in sentence_end:
                num_of_sentences += 1
                i += 1
            else:
                i += 1
        return num_of_sentences

    def char_counter():
        return len(MyContent)

    def char_in_word():
        char_of_words = 0
        for word in clean_text:
            char_of_words += len(word) # sum the lengths of each cleaned word
        return char_of_words

    def find_longest_word(normalized_freq):
        max_length = 0
        longest_word_set = set() # use set to store multiple longest words if any

        for word in clean_text: # finding the longest word(s) by a simple loop
            if len(word) > max_length:
                max_length = len(word)
                longest_word_set = {word}
            elif len(word) == max_length:
                longest_word_set.add(word)

        # Converting the set to a list for sorting
        longest_word_list = list(longest_word_set)
        longest_word_list.sort()

        # Return formatted output based on whether there is one or multiple longest words
        if len(longest_word_list) == 1:
            word = longest_word_list[0]
            freq = normalized_freq[word]
            return f"{'The Longest Word':24}: {word:<24} ({freq:.4f})"
        else:
            result = [f"{'The Longest Words':24}:"]
            for word in longest_word_list:
                freq = normalized_freq[word]
                result.append(f"{word:<25}({freq:.4f})")
            return "\n".join(result)

    def find_shortest_word(normalized_freq):
        min_length = len(clean_text[0])
        shortest_word_set = set() # use set to store multiple shortest words if any

        for word in clean_text: # finding the shortest word(s) by a simple loop
            if len(word) < min_length:
                shortest_word_set = {word}
                min_length = len(word)
            elif len(word) == min_length:
                shortest_word_set.add(word)

        # Converting the set to a list for sorting
        shortest_word_list = list(shortest_word_set)
        shortest_word_list.sort()

        # Return formatted output based on whether there is one or multiple shortest words
        if len(shortest_word_list) == 1:
            word = shortest_word_list[0]
            freq = normalized_freq[word]
            return f"{'The Shortest Word':24}: {word:<24} ({freq:.4f})"
        else:
            result = [f"{'The Shortest Words':24}:"]
            for word in shortest_word_list:
                freq = normalized_freq[word]
                result.append(f"{word:<25}({freq:.4f})")
            return "\n".join(result)

    def word_per_sentence():
        if int(count_sentences()) == 0:
            return 0.00 # handle division by zero if no sentences are found
        else:
            wps = count_words() / count_sentences()
            return f"{wps:.2f}"

    def frequencies_count():
        total_words = count_words()
        normalized_freq = {} # dictionary to store normalized frequencies

        # Count word frequencies
        for word in clean_text:
            if word in word_freq:
                word_freq[word] += 1
            else:
                word_freq[word] = 1

        # finding frequency
        for word, freq in word_freq.items():
            normalized_freq[word] = freq / total_words

        # Sort words by frequency and alphabetically
        sorted_word_freq = sorted(
            normalized_freq.items(),
            key=lambda item: (-item[1], item[0])
        )

        # appending to the list for printing
        freq_output = []
        for word, freq in sorted_word_freq:
            freq_output.append(f"{word:<24}: {freq:.4f}")
        return "\n".join(freq_output), normalized_freq

    # Main function to start the processing and generate the output
    def start_process():
        cleaned_from_punc() # Clean punctuation from the input text
        freq_output, normalized_freq = frequencies_count() # Get word frequencies

        output = (
            f"{'Statistics about '}{input_text[:7]:<7}:".ljust(24) + "\n"
            f"{'#Words':24}: {count_words()}\n"
            f"{'#Sentences':24}: {count_sentences()}\n"
            f"{'#Words/#Sentences':24}: {word_per_sentence()}\n"
            f"{'#Characters':24}: {char_counter()}\n"
            f"{'#Characters (Just Words)':24}: {char_in_word()}\n"
            f"{str(find_shortest_word(normalized_freq))}\n"
            f"{str(find_longest_word(normalized_freq))}\n"
            f"{'Words and Frequencies':24}:\n{freq_output}"
        )
        return output

    input_text = sys.argv[1]
    output_text = sys.argv[2]

    with open(input_text, "r", encoding="utf-8") as MyInput:
        MyContent = MyInput.read() # MyContent is our main text

    # definitions
    punctuation_marks = ",.!?;:\"()[]{}-'…—_<>«»/|\\~`@#$%^&*+=" # for strip
    split_text = MyContent.lower().split() # split the text into words for easy counting
    clean_text = [] # for appending stripped words
    word_freq = {} # dictionary to store word frequencies
    output_write = start_process()

    with open(output_text, "w", encoding="utf-8") as MyOutput:
        MyOutput.write(output_write)

    print("Output written successfully!")


if __name__ == "__main__":
    main()
