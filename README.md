Password Generator & Anagram Checker

A simple, beginner-friendly command-line Python script that performs two utility tasks in one run: generating a random secure password and checking whether two words are anagrams.

##Features

• Random Password Generator: Prompts for a custom password length and generates a random string combining uppercase letters, lowercase letters, numbers, and punctuation symbols.
• Anagram Checker: Accepts two words from the user and verifies if they contain the exact same characters in a different order (e.g., silent and listen).

##Prerequisites

• Python 3.x installed on your system.
• No external libraries are required; the script uses Python's built-in random and string modules.

##How to Run

1. Clone this repository or download the Python script (e.g., main.py).
2. Open your terminal or command prompt and navigate to the project directory.
3. Run the script using Python:
bash
python main.py
Use code with caution.

4. Clone the repository:
   ```bash
   git clone [https://github.com/zunairanadeem-hi/Password-generator.git](https://github.com/zunairanadeem-hi/Password-generator.git)


   
##Example Usage

text
enter the password lenght: 12
password is: k9#P$m2L@vX8
enter the  1st word: silent
enter the 2nd word: listen
word is angram
Use code with caution.

##How It Works

1. Password Generation: Uses string.ascii_letters, string.digits, and string.punctuation to build a pool of characters, then selects characters at random up to the user's specified length using random.choice().
2. Anagram Comparison: Sorts the characters of both input strings alphabetically with sorted() and compares the resulting lists for equality.


