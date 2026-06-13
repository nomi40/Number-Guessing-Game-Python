# Number Guessing Game

A fun and interactive command-line number guessing game built with Python.

## 📋 Description

The Number Guessing Game is a simple yet engaging game where the player tries to guess a random number between 1 and 100 within a limited number of attempts. The game provides helpful hints to guide the player towards the correct number.

## 🎮 How to Play

1. **Start the game** by running the script
2. **Guess a number** between 1 and 100
3. **Receive feedback**:
   - If your guess is too high or too low, you'll be directed accordingly
   - Distance-based hints: "Very Close!", "Close", or "Far off"
4. **Win** by guessing the correct number before running out of attempts
5. **You have 10 chances** to guess the number

## ✨ Features

- 🎯 Interactive number guessing with real-time feedback
- 💡 Smart hint system based on how close your guess is:
  - "Very Close!" - within 5 of the target
  - "Close" - within 15 of the target
  - "Far off" - more than 15 away
- 📊 Attempt counter showing progress
- 🎪 Engaging formatted UI with visual separators
- 🏆 Win/loss tracking with attempt count
- ✅ Input validation - handles invalid entries gracefully

## 🔧 Requirements

- Python 3.x
- No external libraries required (uses only built-in `random` module)

## 🚀 How to Run

1. **Navigate to the project directory**:
   ```bash
   cd c:\Users\PMLS\Desktop\python
   ```

2. **Run the script**:
   ```bash
   python numberGuess.py
   ```

3. **Follow the on-screen prompts** to play the game

## 📝 Example Gameplay

```
========================================
     NUMBER GUESSING GAME    
========================================
Guess the number from 1 to 100
You have 10 Chances

[Attempt 1/10] - 9 remaining
Enter your guess: abc
Please enter a valid Number!

[Attempt 1/10] - 9 remaining
Enter your guess: 50
Wrong ! - Go higher - Close

[Attempt 2/10] - 8 remaining
Enter your guess: 75
Wrong ! - Go lower - Very Close!

[Attempt 3/10] - 7 remaining
Enter your guess: 72

Correct! The number was 72
You Won in 3 attempts
```

## 🔮 Future Enhancement Ideas

- Add difficulty levels (easy, medium, hard with different ranges)
- Implement replay functionality without restarting
- Add a scoring system based on attempts used
- Leaderboard to track high scores
- Time-based challenges

## 📄 License

Free to use and modify for educational purposes.

## 👨‍💻 Author

Noman Ahmed 

---

**Enjoy the game!** 🎉
