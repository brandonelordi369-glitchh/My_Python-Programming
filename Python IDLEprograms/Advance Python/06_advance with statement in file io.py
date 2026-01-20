# You can now use multiple context managers in a single with statement more cleanly
# using the parenthesised context manager.

with (
    open('file1.txt', 'r') as f1,
    open('file2.txt', 'r') as f2
):
    pass  # ...do the rest file process.
