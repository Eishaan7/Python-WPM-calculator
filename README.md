
# Python typing speed test
A lightweight game built in Python to test your typing speed and accuracy. The program generates random sentences from a pool of common words and calculates your performance in real-time.

# Features
- Creates a unique 10 word sentence for every round using a list of 100 different words.
- Calculates your typing speed based on the time taken to complete the sentence.
- Run as many tests as you want in a single session.
- Compares your input against the original sentence letter by letter to give an accurate accuracy percentage.

# How it works
The program measures the time between when you start typing and when you hit enter. It divides the fixed word count (10) by the minutes taken to type the sentence. It also compares your input letter by letter with the original sentence to see how many characters matched perfectly.

# To run the program
- This program requires python >= v3.13.5
- Run main.py