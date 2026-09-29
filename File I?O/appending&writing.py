"""Very easy."""

with open("apndwritng.txt", "w") as file:
        file.write("Creating this file and writing in it.")

try:
    with open("apndwritng.txt", "r") as file:
        file.read()
except FileNotFoundError as fnf:
    print(f"{fnf}.")

else:
    with open("apndwritng.txt", "a+") as file:
        file.write("\nThis is an Example.")
        
        file.seek(0)  # file pointer ko move kiya.
        content = file.read()
        print(content)


'''
append mode mein file pointer initially end par hota hai.
isiliye read karne se poorv seek() function ka prayog karna uchit hai..
'''
