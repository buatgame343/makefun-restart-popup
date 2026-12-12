import os
line = "Restart required: I saw you save that file three times, so naturally this is the perfect moment to close everything and make you prove you meant it."
os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(line + '\n')
print(line)
