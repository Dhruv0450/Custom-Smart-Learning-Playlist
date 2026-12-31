
# Custom Smart Learning Playlist

class LearningPlaylist:

    def __init__(self, lessons):
        self.lessons = lessons
        self.index = 0

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        if self.index < len(self.lessons):
            lesson = self.lessons[self.index]
            self.index += 1
            return lesson

        raise StopIteration

    def reset(self):
        self.index = 0

    def remaining_lessons(self):
        return len(self.lessons) - self.index


def display_lessons(lessons):
    print("\n--- AVAILABLE LESSONS ---")

    for index, lesson in enumerate(lessons, start=1):
        print(f"{index}. {lesson}")


def main():

    lessons = [
        "Python Basics",
        "Variables and Data Types",
        "Conditional Statements",
        "Loops",
        "Functions",
        "Lists and Tuples",
        "Dictionaries and Sets",
        "File Handling",
        "Object-Oriented Programming",
        "Python Comprehensions"
    ]

    playlist = LearningPlaylist(lessons)

    while True:

        print("\n========== SMART LEARNING PLAYLIST ==========")
        print("1. Display all lessons")
        print("2. Start learning")
        print("3. Play next lesson")
        print("4. Show remaining lessons")
        print("5. Reset playlist")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            display_lessons(lessons)

        elif choice == "2":
            playlist.reset()
            print("\nPlaylist started!")

            try:
                print("Now learning:", next(playlist))
            except StopIteration:
                print("No lessons available.")

        elif choice == "3":
            try:
                lesson = next(playlist)
                print("\nNow learning:", lesson)
            except StopIteration:
                print("\nYou have completed all lessons!")

        elif choice == "4":
            print(
                "\nRemaining lessons:",
                playlist.remaining_lessons()
            )

        elif choice == "5":
            playlist.reset()
            print("\nPlaylist reset successfully.")

        elif choice == "6":
            print("\nThank you for learning Python!")
            break

        else:
            print("\nInvalid choice. Enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
