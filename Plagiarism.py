from difflib import SequenceMatcher

with open("file1.txt") as demo_file1 , open("file2.txt") as demo_file2:
    data_file1 = demo_file1.read()
    data_file2 = demo_file2.read()

    matches = SequenceMatcher(None , data_file1 , data_file2).ratio()
    print(f"The plagiarised content is {matches*100}%")
