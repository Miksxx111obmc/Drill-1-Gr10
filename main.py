from pyscript import display, document

def calculate(event):

    age = float(document.getElementById("age1").value)

    if age <= 12:
        result = "You belong to UNDER 12 division."

    elif age <= 14:
        result = "You belong to UNDER 14 division."

    elif age <= 16:
        result = "You belong to UNDER 16 division."

    elif age <= 18:
        result = "You belong to VARSITY division."

    elif age <= 23:
        result = "You belong to COLLEGE division."

    else:
        result = "You are in the ADULT / OPEN AGE category."

    document.getElementById("division").innerText = result