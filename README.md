# 🎮 Python Quiz Game & Case Study

A comprehensive, interactive quiz application built with Python. This project demonstrates core programming concepts including file I/O, data visualization, decorators, and object-oriented programming.

## 🌟 Features

*   **Multiple Categories**: Test your knowledge in General Knowledge, Science, History, Geography, and Sports.
*   **Timed Questions**: Challenge yourself with a 10-second timer per question.
*   **Score Tracking**: Automatically saves your scores and history to both CSV and TXT files.
*   **Data Analysis**: View your game statistics, including average scores and best performances (requires Pandas).
*   **Visualizations**: Generate charts to visualize your progress and answer distribution (requires Matplotlib).
*   **User Profiles**: Track progress for different users.

## 🛠️ Prerequisites

*   Python 3.x
*   (Optional) `pandas` and `matplotlib` for statistics and charts.

## 📦 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/Danish1323/Python-case-study.git
    cd Python-case-study
    ```

2.  **Install optional dependencies** (for charts and stats):
    ```bash
    pip install pandas matplotlib
    ```

## 🚀 How to Play

1.  Run the main script:
    ```bash
    python quiz_game.py
    ```
2.  Enter your **Username** when prompted.
3.  Choose an option from the main menu:
    *   **1. Start New Quiz**: Pick a category or "Mixed" and answer the questions!
    *   **2. View History**: See your recent game logs.
    *   **3. Statistics**: View calculation of your average and best scores.
    *   **4. Charts**: Open graphical reports of your performance.

## 📂 Project Structure

*   `quiz_game.py`: The main application executable containing game logic, classes, and menu.
*   `scores.csv`: Structured data file storing game history (auto-generated).
*   `scores.txt`: Human-readable log of game history (auto-generated).

## 🧠 Technical Highlights

This project serves as a case study for following Python concepts:
*   **Decorators**: `@timer_decorator` and `@quiz_notifier` for aspect-oriented features.
*   **Generators**: `question_generator` for memory-efficient iteration.
*   **Lambdas**: Inline functions for string formatting.
*   **Exception Handling**: Robust error management for file operations and inputs.
*   **File I/O**: Reading and writing data using built-in `csv` and `open()` context managers.

## 🤝 Contributing

Contributions are welcome! Feel free to open an issue or submit a pull request if you have new questions or feature ideas.

## 📜 License

This project is open-source and available for educational use.
