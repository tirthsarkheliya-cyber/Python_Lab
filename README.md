[README.md](https://github.com/user-attachments/files/30453989/README.md)
# 🧾 Interactive Personal Data Collector

A simple, beginner-friendly Python script that interactively collects a user's personal details, displays them along with their **data type** and **memory address**, and calculates the user's approximate **birth year**.

---

## 📌 Problem Statement

Beginners learning Python often struggle to see how variables, data types, and memory work together in a real program. This project solves that by building a small interactive console tool that:

- Takes personal details as input from the user (Name, Age, Height, Favourite Number)
- Demonstrates how Python stores different data types (`str`, `int`, `float`) in memory
- Uses that data to perform a simple, practical calculation — estimating the user's birth year

---

## 🎯 Objectives

- ✅ Collect user input safely using `input()` with appropriate type casting
- ✅ Display each collected value along with its **type** (`type()`) and **memory address** (`id()`)
- ✅ Perform a basic arithmetic operation (birth year estimation) using the collected age
- ✅ Present output in a clean, readable, and user-friendly format
- ✅ Serve as a hands-on learning exercise for Python fundamentals (variables, type casting, f-strings, functions like `id()` and `type()`)

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| **Python 3** | Core programming language |
| Built-in `input()` | Collecting user data |
| Built-in `type()` | Displaying data types |
| Built-in `id()` | Displaying memory addresses |
| f-strings | Formatted, readable output |

No external libraries or dependencies are required — the script runs with a standard Python 3 installation.

---

## 🔄 Program Flow

The diagram below illustrates the step-by-step execution flow of the script:

![Program Flow Diagram](program_flow.png)

**Flow summary:**
1. The program starts and prints a welcome message.
2. It prompts the user to enter their **Name**, **Age**, **Height**, and **Favourite Number**.
3. Each input is cast to its appropriate type (`str`, `int`, `float`).
4. The collected data is displayed along with its type and memory address.
5. The birth year is calculated using the formula: `2026 - Age`.
6. The calculated birth year is displayed.
7. A goodbye message is printed, and the program ends.

---

## ▶️ How to Run

```bash
python3 tirth.py
```

You will be prompted to enter your **Name**, **Age**, **Height** (in meters), and **Favourite Number** — the program will then display your data and estimated birth year.

---

## 📂 Sample Output

```
welcome to the interactive personal data collector!

Please Enter Your Name : Tirth
Please Enter Your Age : 20
Please enter your Height in meters :1.75
Please enter your favourite number :7

 Thank you! Here is the information we collected:

Name: Tirth (Type: <class 'str'>, memory Address: 140312345678960)
Age: 20 (Type: <class 'int'>, memory Address: 140312345678992)
Height: 1.75 (Type: <class 'float'>, memory Address: 140312345679024)
Fav_Number: 7 (Type: <class 'int'>, memory Address: 140312345679056)
Your birth year is approximately: 2006 (based on your age of 20)

Thank you for using the Personal Data Collector. Goodbye!
```

> Note: Memory addresses will vary each time the program runs.

---

## 👤 Author

**Tirth**

---

## 📄 License

This project is open-source and free to use for learning purposes.
