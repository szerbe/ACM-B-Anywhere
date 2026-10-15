#code based off https://www.youtube.com/watch?v=IzzHfZ9BqKw
import sqlite3

connection = sqlite3.connect("SQL database/sandbox.db")
cursor = connection.cursor()
def SQL_update(command: str, data: list):
    output = cursor.execute(command, data)
    connection.commit()
    return output

while True:
    choice = input("Select a choice: D, I, L, Q, U: ").upper()
    if choice == "D":#delete
        id = input("Enter movie ID you want to delete: ")
        data = [id]
        SQL_update("DELETE FROM movies WHERE id=?", data)
        print("Movie deleted")
    elif choice == "I":#insert
        name = input("Enter movie name: ")

        data = [name]
        SQL_update("INSERT INTO `movies` (`name`) VALUES (?)", data)
        print(name + " added")
    elif choice == "L":#list
        movies = cursor.execute("SELECT * FROM movies").fetchall()
        for m in movies:
            print(str(m[0]) + " | " + m[1])
    elif choice == "Q":#quit
        print("Exiting")
        break
    elif choice == "U":#update
        id = input("Provide the ID for the movie you want to update: ")
        name = input("Enter new movie name: ")
        data = [name, id]
        SQL_update("UPDATE movies SET name=? WHERE id=?", data)
        print("Updated movie with ID " + id)
    else:
        print("Invalid choice.")
