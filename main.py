import tkinter as tk


TIMEOUT = 5000  

class DisappearingWritingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Disappearing Text Writing App")
        self.root.geometry("800x600")
        self.root.config(padx=20, pady=20)


        self.timer = None


        self.title_label = tk.Label(
            text="Disappearing Text Writing App",
            font=("Helvetica", 24, "bold"),
            fg="#d32f2f"
        )
        self.title_label.pack(pady=(0, 10))

        self.instruction_label = tk.Label(
            text="Don't stop typing, or all progress will be lost after 5 seconds!",
            font=("Helvetica", 14),
            fg="#555555"
        )
        self.instruction_label.pack(pady=(0, 20))

        self.text_area = tk.Text(
            font=("Helvetica", 14),
            wrap=tk.WORD,
            padx=10,
            pady=10
        )
        self.text_area.pack(expand=True, fill=tk.BOTH)


        self.text_area.bind("<Key>", self.reset_timer)

    def reset_timer(self, event=None):

        if self.timer is not None:
            self.root.after_cancel(self.timer)
        

        self.timer = self.root.after(TIMEOUT, self.clear_text)

    def clear_text(self):

        self.text_area.delete("1.0", tk.END)

        self.timer = None

if __name__ == "__main__":
    root = tk.Tk()
    app = DisappearingWritingApp(root)
    root.mainloop()
