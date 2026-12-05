
import sys

current_key = None
current_count = 0

for line in sys.stdin:

    line = line.strip()

    if not line:
        continue

    try:
        key, count = line.split("\t", 1)
        count = int(count)

    except ValueError:
        continue

    if current_key == key:
        current_count += count

    else:
        if current_key is not None:
            print(current_key + "\t" + str(current_count))

        current_key = key
        current_count = count

if current_key is not None:
    print(current_key + "\t" + str(current_count))
