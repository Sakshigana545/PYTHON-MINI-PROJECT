import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
from data import movies

class GuessTheMovie:
    def __init__(self, root):
        self.root = root
        self.root.title("🎬 Guess the Movie")
        self.index = 0
        self.score = 0

        # Image display
        self.image_label = tk.Label(root)
        self.image_label.pack(pady=10)

        # Entry box
        self.entry = tk.Entry(root, font=("Arial", 16), justify='center')
        self.entry.pack(pady=10)

        # Submit button
        self.submit_btn = tk.Button(root, text="Submit", command=self.check_answer)
        self.submit_btn.pack(pady=5)

        # Result message
        self.result_label = tk.Label(root, text="", font=("Arial", 14))
        self.result_label.pack(pady=5)

        # Load first movie
        self.load_movie()

    def load_movie(self):
        if self.index < len(movies):
            movie = movies[self.index]
            img = Image.open(movie["image"])
            img = img.resize((400, 300))
            photo = ImageTk.PhotoImage(img)
            self.image_label.config(image=photo)
            self.image_label.image = photo  # Keep reference
            self.entry.delete(0, tk.END)
            self.result_label.config(text="")
        else:
            messagebox.showinfo("Game Over", f"Your score: {self.score}/{len(movies)}")
            self.root.quit()

    def check_answer(self):
        user_input = self.entry.get().strip().lower()
        correct_answer = movies[self.index]["answer"].lower()

        if user_input == correct_answer:
            self.result_label.config(text="✅ Correct!", fg="green")
            self.score += 1
        else:
            self.result_label.config(
                text=f"❌ Wrong! The correct answer was: {movies[self.index]['answer']}", fg="red"
            )

        self.index += 1
        self.root.after(2000, self.load_movie)

if __name__ == "__main__":
    root = tk.Tk()
    app = GuessTheMovie(root)
    root.mainloop()
