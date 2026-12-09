Key Points:
- The main source of the game code is located in game.py
    - This file contains the functions for actually playing a round of a game and allows you to play 10 rounds of a game when you run it
- The bootstrap subproject is located in the bst.py and hash_table.py files
    - Both of these are extensions of their respective homework assignments and I added/modified functions from our homework in order to better suit my needs for the project
- The script.py file is what I used to comb through and read the data that I used to generate questions
    - It just uses three APIs that I was able to find and then places all the questions in a list that I put into a json file that is then used in game.py to grab questions
    - One thing to note is that these APIs can't run through each other at the same time, I had to put a time.sleep() in between reading each one so that the program actually grabs all of the information
    - This doesn't affect the overall runtime since I've already saved all the questions into a json file so when you run it, it should work instantaneously
- The main data structures used in my project were the Hash Table and BST
    - The Hash Table had O(1) time complexity for an average case when looking up the correct answer for a question based on its id, it is very efficient in looking up my questions quickly
    - It only took up O(N) space to store the question id and correct answer pairs
    - The BST had O(log N + K) time complexity for an average case where N is the total number of questions in the tree and K is the number of questions that falls within the difficulty range
    - It took up O(H + K) where H is the height of the tree and K is the size of possible available questions to ask

Lessons Learned:
- Be mindful of what APIs you pull data from when you use them, I used OpenTDB to get mine and I had to put in a time.sleep() so that I could actually access all three APIs in the same file, this only matters for the one time that I need to get this data but if it were a constantly updating thing, then this would be a big issue
- The actual core engine of the game wasn't as difficult to create as I first thought it would be, once I had my bootstrap part of the project done, it made the rest of it a lot more manageable
    - It kind of connects to the whole idea of breaking a big problem into smaller problems, once I solved the smaller problems, the big problem didn't seem like as big of an issue

Use of AI:
- The Gemini Notebook was very useful in helping me plan out my project and on getting me started
    - I always struggle with starting a project because sometimes I'm overwhelmed and I don't know what the first step I should take is
    - The Notebook helped me identify that first step and was really useful in guiding me throughout my use of the whole project
    - It was also very helpful with the code for script.py since some of the files I was using were a little hard to organize and I haven't had a ton of experience pulling data from APIs
