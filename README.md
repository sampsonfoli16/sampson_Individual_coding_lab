# Lab 2: Plagiarism Detector
## Project Overview
This program checks two essays for plagiarism by looking at what they say using Python.
## Files in this Repository
- plagiarism_detector.py. Main Python script
- essay1.txt. Essay to compare
- essay2.txt. Second essay to compare
- README.md. Instructions on how to use it
## Requirements
- You need Python 3 on your computer
## Usage Instructions
Step 1. Clone the repository:
git clone https://github.com/sampsonfoli16/lab2_sampsonfoli.git

Step 2. Go into the folder:
cd lab2_sampsonfoli

Step 3. Run the program:
python plagiarism_detector.py

Step 4. Follow the prompts:
- The program will load both essays for you
- It will show all the words that are in both essays
- You will be asked to enter a word to search for
- It will show the final percentage of plagiarism and what it means
## How Plagiarism is Calculated
The program takes each essay and makes a list of just the unique words.
Then it finds the words that are in both lists and counts all the unique words.
It calculates plagiarism by dividing the shared words by all words and multiplying by 100.
If the result is 50% or more it flags it as plagiarism.
