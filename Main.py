file = open("Codingal.txt", "w")

name = input("Enter student name: ")
fav_subject = input("Enter favorite subject: ")

intro = "Name: " + name + "\nFavorite Subject: " + fav_subject + "\n\n"

file.write(intro)
file.close()

print("Student introduction written successfully!\n")


file = open("Codingal.txt", "a")

name = input("Enter another student name: ")
fav_subject = input("Enter favorite subject: ")

intro = "Name: " + name + "\nFavorite Subject: " + fav_subject + "\n\n"

file.write(intro)
file.close()

print("Student introduction appended successfully!\n")


file = open("Codingal.txt", "r")

print("----- Student Records -----")
print(file.read())

file.close()
