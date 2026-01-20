import os

def createTables(n):
    os.makedirs("tables", exist_ok=True)

    tables = ""
    for i in range(1, 11):
        tables += f"{n} * {i} = {n * i}\n"
    
    with open(f"tables/table_of_{n}.txt", 'w') as f:
        f.write(tables)


for i in range(1, 22):
    createTables(i)
