
def Exercise1():
    user_filePath = input("Please enter the file path: ")
    print("File path entered:", user_filePath, "\n")

    with open(user_filePath) as text_file:
        lines = text_file.readlines()
        for line in lines:
            print(line.strip())

    print("\n\n*---------------------------------------------*\n" \
    "*---------------------------------------------*\n")


    average = 0
    item = 0
    csv_filePath = input("Please enter the CSV file path: ")
    print("CSV file path entered:", csv_filePath, "\n")
    with open(csv_filePath) as csv_file:
        lines = csv_file.readlines()
        for line in lines[1:]:
            id, number = line.strip().split(",")
            number = float(number)
            average += number
    print("Average:", average/(len(lines)-1))


    print("\n\n*---------------------------------------------*\n" \
    "*---------------------------------------------*\n")

    user_ignore_words = input("Please enter the words to ignore (comma-separated): ")
    ignore_words = [word.strip() for word in user_ignore_words.split(",")]

    text_filePath = input("Please enter the file path: ")
    with open(text_filePath) as text_file:
        lines = text_file.readlines()
        for line in lines:
            if (word in line for word in ignore_words):
                continue
            else:
                print(line.strip())


def Exercise2():

    alphabet_lowercase = "abcdefghijklmnopqrstuvwxyz"
    aplphabet_uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def decode_caesar_cipher(text: str, shift: int):
        result = []
        for char in text:
            if char.islower():
                index = (alphabet_lowercase.index(char) - shift) % 26
                result.append(alphabet_lowercase[index])
            elif char.isupper():
                index = (aplphabet_uppercase.index(char) - shift) % 26
                result.append(aplphabet_uppercase[index])
            else:
                result.append(char)
        return ''.join(result)

    def encode_caesar_cipher(text: str, shift: int):
        result = []
        for char in text:
            if char.islower():
                index = (alphabet_lowercase.index(char) + shift) % 26
                result.append(alphabet_lowercase[index])
            elif char.isupper():
                index = (aplphabet_uppercase.index(char) + shift) % 26
                result.append(aplphabet_uppercase[index])
            else:
                result.append(char)
        return ''.join(result)

    
    def open_read_file(file_path: str):
        print("File path entered:", file_path, "\n")

        with open(file_path, 'r') as file:
            return file.read()

    def export_to_file(file_path: str, content: str, type: str):
        with open(file_path + "_" + type + ".txt", 'w') as file:
            file.write(content)
        
    def main():
        caesarCipher_filePath = input("Please enter the file path for the Caesar Cipher: ")
        user_choice = input("Do you want to encode or decode the text? (Enter 'encode' or 'decode'): ").strip().lower()
        shift = int(input("Please enter the shift value: "))
        text = open_read_file(caesarCipher_filePath)
        result_text = ""

        if user_choice == "encode":
            result_text = encode_caesar_cipher(text, shift)
            print("\nEncoded Text:\n", result_text)

        elif user_choice == "decode":
            result_text = decode_caesar_cipher(text, shift)
            print("\nDecoded Text:\n", result_text)
        else:
            print("Invalid choice. Please enter 'encode' or 'decode'.")
            return
        
        export_filePath = input("Please enter the file name for the exported Caesar Cipher: ")
        export_to_file(export_filePath, result_text, user_choice)

    main()
def Exercise3():
    print("")

def main():
    while True:
        UserInput = int(input("\nPlease enter the exercise number you want to run (1-3): "))
        match UserInput:
            case 1:
                Exercise1()
            case 2:
                Exercise2()
            case 3:
                Exercise3()
            case _:
                print("Invalid exercise number.")
main()