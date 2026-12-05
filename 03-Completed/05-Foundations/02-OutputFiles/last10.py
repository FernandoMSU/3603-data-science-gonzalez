# coding: utf-8
scores = [82, 91, 76, 88, 95]
len(scores)                  # not shown: it's not the last line
sum(scores) / len(scores)    # shown
print(len(scores))
print(sum(scores) / len(scores))
tax_rate = 0.08
total = 100 * (1 + tax_rate)
total
message = 'Hello'
message
# Show the first 5 commands in this session
get_ipython().run_line_magic('history', '-n 1-5')
# Save history to a file
get_ipython().run_line_magic('save', '-f 02-OutputFiles/my_session.py 1-5')
get_ipython().run_line_magic('history', '-n -l 10')
last = get_ipython().execution_count - 1
first = max(1, last - 9)

get_ipython().run_line_magic(
    "save",
    f"-f 02-OutputFiles/last10.py {first}-{last}"
)
