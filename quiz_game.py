
import time
import csv
import os
import random
import sys
from datetime import datetime

# trying to import optional stuff
try:
    import pandas as pd
    import matplotlib.pyplot as plt
    HAS_PANDAS = True
except ImportError:
    HAS_PANDAS = False 
    # print("debug: pandas not found")

# ==========================================
#              QUESTION BANK
# ==========================================
# Contins 20 questions across 5 categories

q_list = [
    # General Knowldge
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A) Venus", "B) Jupiter", "C) Mars", "D) Saturn"],
        "answer": "C",
        "category": "General Knowledge"
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["A) Charles Dickens", "B) William Shakespeare", "C) Mark Twain", "D) Jane Austen"],
        "answer": "B",
        "category": "General Knowledge"
    },
    {
        "question": "What is the capital of Japan?",
        "options": ["A) Seoul", "B) Tokyo", "C) Beijing", "D) Bangkok"],
        "answer": "B",
        "category": "General Knowledge"
    },
    {
        "question": "Which element has the chemical symbol 'O'?",
        "options": ["A) Gold", "B) Silver", "C) Oxygen", "D) Iron"],
        "answer": "C",
        "category": "General Knowledge"
    },

    # Science
    {
        "question": "What is the speed of light?",
        "options": ["A) 3 × 10^8 m/s", "B) 3 × 10^6 m/s", "C) 3 × 10^5 m/s", "D) 3 × 10^9 m/s"],
        "answer": "A",
        "category": "Science"
    },
    {
        "question": "What is the hardest natural substance on Earth?",
        "options": ["A) Gold", "B) Iron", "C) Diamond", "D) Platinum"],
        "answer": "C",
        "category": "Science"
    },
    {
        "question": "Which organ pumps blood throughout the human body?",
        "options": ["A) Brain", "B) Lungs", "C) Kidneys", "D) Heart"],
        "answer": "D",
        "category": "Science"
    },
    {
        "question": "What is the boiling point of water at sea level?",
        "options": ["A) 50°C", "B) 100°C", "C) 150°C", "D) 200°C"],
        "answer": "B",
        "category": "Science"
    },

    # History
    {
        "question": "Who was the first President of India?",
        "options": ["A) Jawaharlal Nehru", "B) Dr. Rajendra Prasad", "C) Sardar Patel", "D) Subhash Chandra Bose"],
        "answer": "B",
        "category": "History"
    },
    {
        "question": "In which year did World War II end?",
        "options": ["A) 1942", "B) 1945", "C) 1948", "D) 1950"],
        "answer": "B",
        "category": "History"
    },
    {
        "question": "Who discovered America?",
        "options": ["A) Vasco da Gama", "B) Christopher Columbus", "C) James Cook", "D) Marco Polo"],
        "answer": "B",
        "category": "History"
    },
    {
        "question": "The Titanic sank in which year?",
        "options": ["A) 1910", "B) 1912", "C) 1914", "D) 1916"],
        "answer": "B",
        "category": "History"
    },

    # Geography
    {
        "question": "Which is the largest ocean in the world?",
        "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
        "answer": "D",
        "category": "Geography"
    },
    {
        "question": "Which country has the largest population?",
        "options": ["A) India", "B) China", "C) USA", "D) Russia"],
        "answer": "A",
        "category": "Geography"
    },
    {
        "question": "Mount Everest is located in which mountain range?",
        "options": ["A) Andes", "B) Rockies", "C) Alps", "D) Himalayas"],
        "answer": "D",
        "category": "Geography"
    },
    {
        "question": "Which is the longest river in the world?",
        "options": ["A) Amazon", "B) Nile", "C) Yangtze", "D) Mississippi"],
        "answer": "B",
        "category": "Geography"
    },

    # Sports
    {
        "question": "Which sport is known as the 'king of sports'?",
        "options": ["A) Cricket", "B) Basketball", "C) Soccer (Football)", "D) Tennis"],
        "answer": "C",
        "category": "Sports"
    },
    {
        "question": "How many players are there in a cricket team?",
        "options": ["A) 9", "B) 10", "C) 11", "D) 12"],
        "answer": "C",
        "category": "Sports"
    },
    {
        "question": "Which country hosted the 2020 Olympics?",
        "options": ["A) China", "B) Japan", "C) Brazil", "D) UK"],
        "answer": "B",
        "category": "Sports"
    },
    {
        "question": "Who is known as the 'God of Cricket'?",
        "options": ["A) Ricky Ponting", "B) Virat Kohli", "C) Sachin Tendulkar", "D) MS Dhoni"],
        "answer": "C",
        "category": "Sports"
    }
]

# ==========================================
#          UTILITIES & DECORATORS
# ==========================================

def quiz_notifier(f):
    """just prints a banner when quiz start"""
    def wrapper(*args, **kwargs):
        print("\n" + "="*50)
        print("🎯 Starting New Quiz...")
        print("="*50 + "\n")
        return f(*args, **kwargs)
    return wrapper

def timer_decorator(f):
    """decorator to time questions"""
    def wrapper(*args, **kwargs):
        print("⏰ Question Timer Started... (10s)")
        # using perf_counter for better accuracy
        t1 = time.perf_counter()
        res = f(*args, **kwargs)
        return res
    return wrapper

# generator for questions
def question_generator(q_data):
    for x in q_data:
        yield x

# lambda to format string for file
format_score = lambda d, s, t, c, tm, u: f"{d} | Score: {s}/{t} | Category: {c} | Time: {tm}s | User: {u}\n"

# --- File input output code ---

def save_txt(fname, data):
    try:
        # unpacking the tuple
        d, s, t, c, tm, u = data
        line = format_score(d, s, t, c, tm, u)
        
        with open(fname, "a") as f:
            f.write(line)
    except Exception as e:
        print(f"error writing txt: {e}")

def save_csv(fname, data):
    exists = os.path.isfile(fname)
    try:
        with open(fname, 'a', newline='') as f:
            w = csv.writer(f)
            if not exists:
                w.writerow(["date", "score", "total", "category", "time_sec", "username"])
            w.writerow(data)
    except Exception as e:
        print(f"error writing csv: {e}")

def get_history(fname):
    if not os.path.exists(fname):
        return []
    with open(fname, 'r') as f:
        return f.readlines()

# ==========================================
#              QUIZ CLASS
# ==========================================

class QuizGame:
    def __init__(self, user, cat="Mixed"):
        self.username = user
        self.category = cat
        self._score = 0
        self.total = 10
        self.questions = []
        self.times = []
        self.wrong = 0
        self.correct = 0
        
        self.load_q()

    def load_q(self):
        # check category
        if self.category == "Mixed" or self.category == "5":
            temp = q_list.copy()
            random.shuffle(temp)
            self.questions = temp[:self.total]
        else:
            # list comp to filter
            filtered = [x for x in q_list if x['category'] == self.category]
            
            if len(filtered) < self.total:
                self.questions = filtered
                self.total = len(filtered)
            else:
                random.shuffle(filtered)
                self.questions = filtered[:self.total]

    @quiz_notifier
    def start(self):
        print(f"Category: {self.category}")
        print(f"Total Questions: {self.total}")
        print("Time per question: 10 seconds")
        print("-" * 30)

        gen = question_generator(self.questions)
        idx = 1
        t_start = time.perf_counter()

        for q in gen:
            print(f"\nQuestion {idx}/{self.total}")
            
            # call the timed function
            res, t = self.ask(q)
            self.times.append(t)
            
            if res:
                self._score += 1
                self.correct += 1
                print(f"✓ Correct! Time: {t:.2f}s")
            else:
                self.wrong += 1
                print(f"✗ Wrong! The answer was {q['answer']}. Time: {t:.2f}s")
            
            print(f"Current Score: {self._score}/{idx}")
            idx += 1
            print("-" * 20)

        t_end = time.perf_counter()
        final_time = round(t_end - t_start, 2)
        
        print("\n" + "="*40)
        print("📊 QUIZ COMPLETED!")
        print("="*40)
        print(f"Final Score: {self._score}/{self.total}")
        print(f"Total Time: {final_time}s")
        
        self.save_res(final_time)

    @timer_decorator
    def ask(self, q):
        print(f"{q['question']}")
        for o in q['options']:
            print(o)
            
        t1 = time.perf_counter()
        
        try:
            ans = input("\nYour Answer (A/B/C/D): ").strip().upper()
        except:
            ans = ""

        t2 = time.perf_counter()
        dur = t2 - t1
        
        # 10.5 seconds timeout logic (approx)
        if dur > 10.5:
            print("\n⌛ Time's Up!")
            return False, dur

        if ans == q['answer']:
            return True, dur
        return False, dur

    def save_res(self, time_spent):
        d_str = datetime.now().strftime("%Y-%m-%d")
        # tuple data
        data = (d_str, self._score, self.total, self.category, int(time_spent), self.username)
        
        save_txt("scores.txt", data)
        save_csv("scores.csv", data)
        print("✅ Score saved successfully!")
    
    def show_history(self):
        print("\n--- Recent History ---")
        lines = get_history("scores.txt")
        if not lines:
            print("No history found.")
        else:
            # get last 5
            for l in lines[-5:]:
                print(l.strip())
    
    def show_stats(self):
        if not HAS_PANDAS:
            print("\nPandas not installed. cant show stats.")
            return

        try:
            df = pd.read_csv("scores.csv")
            if df.empty:
                print("No data.")
                return

            print("\n📈 STATISTICS")
            udf = df[df['username'] == self.username]
            
            if udf.empty:
                print(f"No stats for {self.username}")
                return

            avg = udf['score'].mean()
            best = udf['score'].max()
            count = len(udf)
            
            print(f"User: {self.username}")
            print(f"Games Played: {count}")
            print(f"Average Score: {avg:.2f}")
            print(f"Best Score: {best}")
            
        except Exception as e:
            print(f"error: {e}")

    def plot(self):
        if not HAS_PANDAS:
            print("\nMatplotlib/Pandas not installed.")
            return

        try:
            df = pd.read_csv("scores.csv")
            udf = df[df['username'] == self.username]
            
            if udf.empty:
                print("Not enough data.")
                return

            # Plot 1: Bar
            plt.figure(figsize=(10, 4))
            
            plt.subplot(1, 3, 1)
            plt.bar(range(len(udf)), udf['score'])
            plt.title('Score Progression')
            
            # Plot 2: Pie
            last = udf.iloc[-1]
            c = last['score']
            w = last['total'] - c
            
            plt.subplot(1, 3, 2)
            plt.pie([c, w], labels=['Correct', 'Wrong'], autopct='%1.1f%%')
            plt.title('Last Quiz')

            plt.tight_layout()
            plt.show()

        except Exception as e:
            print(f"plot error: {e}")

# ==========================================
#              MAIN LOOP
# ==========================================

def menu():
    print("\n" + "╔" + "═"*40 + "╗")
    print("║        PYTHON QUIZ GAME v2.0          ║")
    print("╚" + "═"*40 + "╝")

    name = input("\nEnter your name: ").strip()
    if not name:
        name = "Guest"
    
    user = name
    
    while True:
        print(f"\nLogged in as: {user}")
        print("1. Start New Quiz")
        print("2. View History")
        print("3. Statistics")
        print("4. Charts")
        print("5. Exit")

        try:
            ch = input("\nEnter choice: ")
            
            if ch == '1':
                print("\nChoose category:")
                print("1. General Knowledge")
                print("2. Science")
                print("3. History")
                print("4. Geography")
                print("5. Mixed")
                
                c_ch = input("\nEnter choice (1-5): ")
                
                cats = {
                    "1": "General Knowledge",
                    "2": "Science", 
                    "3": "History",
                    "4": "Geography",
                    "5": "Mixed"
                }
                
                sel = cats.get(c_ch, "Mixed")
                
                # init game
                g = QuizGame(user, sel)
                g.start()
                
                input("\nPress Enter to continue...")
                
            elif ch == '2':
                g = QuizGame(user)
                g.show_history()
                input("\nPress Enter...")

            elif ch == '3':
                g = QuizGame(user)
                g.show_stats()
                input("\nPress Enter...")

            elif ch == '4':
                print("Opening charts...")
                g = QuizGame(user)
                g.plot()
                input("\nPress Enter...")

            elif ch == '5':
                print("\nBye! 👋")
                sys.exit()
            else:
                print("Invalid choice.")

        except KeyboardInterrupt:
            print("\n\nExiting...")
            sys.exit()
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    menu()
