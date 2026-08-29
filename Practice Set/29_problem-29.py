# Use the walrus operator in a list comprehension to store lengths of words from ["python", "rocks", "ai"]
# in a list while filtering out words shorter than 4 characters.

given_list = ["python", "rocks", "ai"]

filtered_list = [length for i in given_list if (length:=len(i)) >= 4]

print(given_list, filtered_list, sep='\n')
