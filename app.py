"""
Campus FAQ Assistant
A beginner-friendly college FAQ chatbot built with Python and Tkinter.
Run: python app.py
"""

import tkinter as tk
from tkinter import scrolledtext
from difflib import SequenceMatcher
from datetime import datetime

FAQS = [
    {
        "questions": ["what are the college timings", "college timing", "when does college start", "when does college end"],
        "answer": "College timings depend on your department and timetable. Please check the latest timetable issued by your department."
    },
    {
        "questions": ["where is the college", "college address", "college location"],
        "answer": "Please refer to your college's official website or student handbook for the latest campus address and directions."
    },
    {
        "questions": ["how can i contact the office", "college office contact", "office phone number"],
        "answer": "For official enquiries, contact the college administrative office using the phone number or email listed on the college website."
    },
    {
        "questions": ["what documents are needed for admission", "admission documents", "documents required for admission"],
        "answer": "Common admission documents include 10th and 12th marksheets, leaving certificate, identity proof, photographs, and applicable entrance-exam documents. Confirm the exact list with the admission office."
    },
    {
        "questions": ["how do i pay fees", "fee payment", "college fees payment"],
        "answer": "Use the official fee-payment method shared by the college accounts department. Always keep the payment receipt."
    },
    {
        "questions": ["where can i get my timetable", "class timetable", "lecture timetable"],
        "answer": "Your timetable is usually shared by your department or faculty. Check the official student portal or department notice board."
    },
    {
        "questions": ["how do i get a bonafide certificate", "bonafide certificate", "bonafide"],
        "answer": "Contact the administrative office or student section and ask for the bonafide certificate application procedure."
    },
    {
        "questions": ["how do i get a library card", "library card", "library timings"],
        "answer": "Visit the college library with your student ID and ask the librarian about membership, card issue, and library timings."
    },
    {
        "questions": ["when are exams", "exam dates", "examination schedule"],
        "answer": "Exam dates are announced by the examination department. Check official notices and your student portal for updates."
    },
    {
        "questions": ["how do i contact my teacher", "faculty contact", "teacher contact"],
        "answer": "Use the official communication channel provided by your department. Avoid sharing personal contact details without permission."
    },
    {
        "questions": ["is attendance compulsory", "attendance rules", "minimum attendance"],
        "answer": "Attendance requirements are governed by your institution's current academic rules. Confirm the minimum requirement with your department."
    },
    {
        "questions": ["what courses are available", "departments", "available branches"],
        "answer": "For the current list of courses and departments, refer to the college prospectus or official website."
    },
    {
        "questions": ["hello", "hi", "hey"],
        "answer": "Hello! I am the Campus FAQ Assistant. Ask me about admissions, fees, exams, library, timetable, or college services."
    },
    {
        "questions": ["thank you", "thanks"],
        "answer": "You're welcome! Ask me if you have another campus-related question."
    },
]

def normalize(text):
    return " ".join("".join(ch.lower() if ch.isalnum() else " " for ch in text).split())

def get_answer(user_text):
    query = normalize(user_text)
    if not query:
        return "Please type a question so I can help."

    best_score = 0
    best_answer = None

    for item in FAQS:
        for known_question in item["questions"]:
            known = normalize(known_question)
            score = SequenceMatcher(None, query, known).ratio()
            if query in known or known in query:
                score = max(score, 0.82)
            if score > best_score:
                best_score = score
                best_answer = item["answer"]

    if best_score >= 0.42:
        return best_answer

    return (
        "Sorry, I couldn't find an exact answer. Try asking about college timings, "
        "admissions, fees, timetable, exams, library, attendance, or bonafide certificates. "
        "For official information, contact the college office."
    )

class CampusFAQApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Campus FAQ Assistant")
        self.root.geometry("760x600")
        self.root.minsize(620, 500)
        self.root.configure(bg="#eef2f7")

        header = tk.Frame(root, bg="#173b67", padx=20, pady=18)
        header.pack(fill="x")
        tk.Label(
            header, text="Campus FAQ Assistant",
            font=("Arial", 21, "bold"), fg="white", bg="#173b67"
        ).pack(anchor="w")
        tk.Label(
            header, text="Ask common questions about college services",
            font=("Arial", 10), fg="#dce8f5", bg="#173b67"
        ).pack(anchor="w", pady=(4, 0))

        self.chat = scrolledtext.ScrolledText(
            root, wrap=tk.WORD, font=("Arial", 11),
            bg="white", fg="#202938", padx=12, pady=12,
            state="disabled", relief="flat", borderwidth=0
        )
        self.chat.pack(fill="both", expand=True, padx=18, pady=(18, 10))
        self.chat.tag_config("user", foreground="#174a7e", font=("Arial", 11, "bold"))
        self.chat.tag_config("bot", foreground="#176b45", font=("Arial", 11, "bold"))

        input_frame = tk.Frame(root, bg="#eef2f7", padx=18, pady=12)
        input_frame.pack(fill="x")
        self.entry = tk.Entry(input_frame, font=("Arial", 12), relief="solid", bd=1)
        self.entry.pack(side="left", fill="x", expand=True, ipady=9)
        self.entry.bind("<Return>", self.send_message)

        send_button = tk.Button(
            input_frame, text="Send", command=self.send_message,
            bg="#1761a0", fg="white", activebackground="#124b7d",
            activeforeground="white", font=("Arial", 10, "bold"),
            relief="flat", padx=20, pady=10, cursor="hand2"
        )
        send_button.pack(side="left", padx=(10, 0))

        bottom = tk.Frame(root, bg="#eef2f7", padx=18, pady=(0, 14))
        bottom.pack(fill="x")
        tk.Label(
            bottom, text="Try: “How do I get a bonafide certificate?”",
            font=("Arial", 9), fg="#596579", bg="#eef2f7"
        ).pack(side="left")
        tk.Button(
            bottom, text="Clear chat", command=self.clear_chat,
            font=("Arial", 9), relief="flat", bg="#dce4ee",
            fg="#26364a", padx=10, pady=5, cursor="hand2"
        ).pack(side="right")

        self.add_message("Bot", "Hello! I am your Campus FAQ Assistant. What would you like to know?")
        self.entry.focus_set()

    def add_message(self, sender, message):
        self.chat.configure(state="normal")
        tag = "user" if sender == "You" else "bot"
        self.chat.insert(tk.END, f"{sender}  ", tag)
        self.chat.insert(tk.END, f"{message}\n\n")
        self.chat.configure(state="disabled")
        self.chat.see(tk.END)

    def send_message(self, event=None):
        question = self.entry.get().strip()
        if not question:
            return
        self.entry.delete(0, tk.END)
        self.add_message("You", question)
        self.add_message("Assistant", get_answer(question))

    def clear_chat(self):
        self.chat.configure(state="normal")
        self.chat.delete("1.0", tk.END)
        self.chat.configure(state="disabled")
        self.add_message("Bot", "Chat cleared. Ask me a campus-related question!")

if __name__ == "__main__":
    root = tk.Tk()
    app = CampusFAQApp(root)
    root.mainloop()
