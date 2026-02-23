from datetime import datetime

#ask user to enter a note
note = input("enter your notes: ")

# current date and time
current_time = datetime.now()
formatted_time = current_time.strftime("%Y - %m - %d %H: %M ")

# Start ID = 1
new_id = 1

try:
    with open ("notes.txt", "r" ) as file:
        lines = file.readlines()
        if len(lines) > 0:
            last_line = lines[-1]
            last_id = int(last_line.split("|")[0].split(":")[1].strip())
            new_id = last_id + 1
except:
    pass

# open file in append mode
with open("notes.txt", "a") as file:
    file.write(f"ID: {new_id} | Date: {formatted_time} | Note: {note}\n")

print("Your note has been saved successfully!")
