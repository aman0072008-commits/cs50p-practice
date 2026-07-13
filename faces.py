def main():
    print(convert(input("what's your face? ")))

def convert(face):
    if face == ":)":
        return "😊"
    elif face == ":(":
        return "☹️"
    
    else:
        return "I don't recognize that face."