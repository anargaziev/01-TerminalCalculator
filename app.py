import math
import streamlit as st


def format_number(number):
    number = round(number, 4)
    if number.is_integer():
        return int(number)
    return number


def calculate(num1, num2, operation):
    if operation == "+":
        return num1 + num2, None
    elif operation == "-":
        return num1 - num2, None
    elif operation == "*":
        return num1 * num2, None
    elif operation in ["/", "%", "//"]:
        if num2 == 0:
            return None, "Cannot divide by zero!"
        if operation == "/":
            return num1 / num2, None
        if operation == "%":
            return num1 % num2, None
        return num1 // num2, None
    elif operation == "**":
        if num1 < 0 and not num2.is_integer():
            return None, "Cannot raise a negative number to a fractional power!"
        return num1 ** num2, None
    elif operation == "sqrt":
        if num1 < 0:
            return None, "Cannot take the square root of a negative number!"
        return math.sqrt(num1), None


st.title("🧮 Calculator")
st.write("Enter the numbers, choose an operation and press =.")

c1, c2, c3, c4, c5 = st.columns([3, 2, 3, 1, 3], vertical_alignment="center")

text1 = c1.text_input("First number", placeholder="8", label_visibility="collapsed")
operation = c2.selectbox(
    "Operation",
    ["+", "-", "*", "/", "**", "%", "//", "sqrt"],
    label_visibility="collapsed"
)
text2 = c3.text_input("Second number", placeholder="4", label_visibility="collapsed")

if c4.button("="):
    try:
        num1 = float(text1)
        num2 = float(text2) if operation != "sqrt" else 0.0
    except ValueError:
        st.error("Error: Please enter a valid number!")
    else:
        result, error = calculate(num1, num2, operation)
        if error:
            st.error("Error: " + error)
        else:
            c5.markdown(f"## {format_number(result)}")