# 🧮 Calculator (Streamlit)

A clean and interactive calculator built with **Python** and **Streamlit**.
Type two numbers, choose an operation, and press **=** to see the result instantly, laid out in a single row just like a real calculator: `8 + 4 = 12`.

This project started as a terminal-based calculator (`main.py`) and was then rebuilt with a graphical user interface (`app.py`) using Streamlit.

---

## ✨ Features

- ➕ **8 operations**: addition, subtraction, multiplication, division, power (`**`), modulo (`%`), floor division (`//`) and square root (`sqrt`)
- 🧾 **Calculator-style layout**: number, operation, number, `=` button and result in one row
- 🔢 **Decimal support**: works with whole numbers and decimals (e.g. `2.5`)
- ✨ **Clean results**: whole-number results are shown without `.0` (`21`, not `21.0`), and results are rounded to 4 decimal places
- 🛡️ **Error handling** with clear red messages for:
  - invalid (non-numeric) input
  - division by zero
  - square root of a negative number
  - fractional power of a negative number
- 🖥️ **Two versions**: a terminal version and a web (GUI) version

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Main programming language |
| Streamlit | Building the web interface |
| math (built-in) | Square root calculation |
| PyCharm | Development environment |
| Git & GitHub | Version control and hosting |

---

## 📁 Project Structure

```
01-TerminalCalculator/
├── app.py      # Streamlit web version (graphical interface)
├── main.py     # Terminal version (text-based calculator)
└── README.md   # Project documentation
```

---

## 🚀 Installation

1. **Clone the repository**

```bash
git clone https://github.com/anargaziev/01-TerminalCalculator.git
cd 01-TerminalCalculator
```

2. **Install Streamlit**

```bash
pip install streamlit
```

---

## ▶️ Usage

**Web version (recommended):**

```bash
streamlit run app.py
```

Your browser will open automatically at `http://localhost:8501`.

**Terminal version:**

```bash
python main.py
```

---

## 🧠 How It Works

- **`calculate()` function**: Contains all the math logic and returns two values: the result and an error message. This keeps the calculation separate from the interface, a common practice in real projects.
- **`format_number()` function**: Rounds the result and removes the trailing `.0` from whole numbers.
- **`st.columns()`**: Splits the row into five columns so the calculator reads left to right.
- **`label_visibility="collapsed"`**: Hides the labels above the inputs for a clean, single-line look.
- **`st.text_input` + `float()`**: Reads the user's input and converts it to a number.
- **`try / except / else`**: Catches invalid input; the calculation runs only if the conversion succeeds.
- **`st.error()`**: Shows errors in a red box instead of crashing the app.

---

## 📚 What I Learned

- Turning a `while`-loop terminal program into a web application
- Writing functions that return multiple values
- Separating logic from the user interface
- Handling errors with `try / except / else`
- Building layouts with Streamlit columns
- Fixing Git branch issues (`main` vs `master`) and updating a GitHub project

---

## 🔮 Future Improvements

- [ ] Calculation history
- [ ] Button-based keypad like a phone calculator
- [ ] Scientific functions (sin, cos, log)
- [ ] Deploy the app online with Streamlit Community Cloud

---

## 👤 Author

**Anar Gaziyev**
GitHub: [@anargaziev](https://github.com/anargaziev)

This project is part of my journey to becoming an AI Engineer, where I build one project at a time and share it on GitHub.
