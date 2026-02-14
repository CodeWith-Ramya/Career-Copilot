from agent import extract_profile_data
import sys

if __name__ == "__main__":
    print("Paste resume text.")
    print("After finishing, press Ctrl + Z and then press Enter.\n")

    text = sys.stdin.read()

    result = extract_profile_data(text)
    print(result)



