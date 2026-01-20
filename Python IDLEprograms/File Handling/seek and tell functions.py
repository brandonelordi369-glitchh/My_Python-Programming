f = open("seekfile.txt", "w")
l = "123456789tetharryis"
f.write(l)
f.close()


# seek() function

with open('seekfile.txt', 'r') as f:
  # Move to the 10th byte in the file
  f.seek(10)

  # Read the next 5 bytes
  data = f.read(5)
  print(data)

print('\n')


# tell() function

with open('seekfile.txt', 'r') as f:
  # Read the first 10 bytes
  data = f.read(10)
  print(data)

  # Save the current position
  current_position = f.tell()
  print(current_position)

  # Seek to the saved position
  f.seek(current_position)
  
  data2 = f.read(10)
  print(data2)

print('\n')


# truncate() function

with open('samtrun.txt', 'w') as f:
  f.write('Hello World!')
  f.truncate(5)

with open('samtrun.txt', 'r') as f:
  print(f.read())
