from pyscript import document

def checkPassword(event):

    password = document.getElementById("password").value

    hasLetter = False
    hasNumber = False

    for char in password:
        if char.isalpha():
            hasLetter = True
        if char.isdigit():
            hasNumber = True

    if len(password) < 10:
        document.getElementById("result").innerHTML = "Password must be at least 10 characters long. <br><img src='goofy.PNG' width='150'>"

    elif hasLetter == False:
        document.getElementById("result").innerHTML = "Password must contain at least one letter."

    elif hasNumber == False:
        document.getElementById("result").innerHTML = "Password must contain at least one number."

    else:
        document.getElementById("result").innerHTML = "Account successfully created!"