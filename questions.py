questions = {
    "python": {
        "junior": [
            {
                "question": "Python'da list va tuple farqi nima?",
                "options": ["A) Hech qanday farq yo'q", "B) List o'zgaruvchan, tuple o'zgarmas", "C) Tuple faqat raqamlarni saqlaydi", "D) List faqat bitta tur saqlaydi"],
                "correct": "B",
                "explanation": "Listlar o'zgaruvchan (mutable) - elementlarini o'zgartirish, qo'shish yoki o'chirish mumkin. Tupllar o'zgarmas (immutable) - yaratgandan keyin o'zgartirib bo'lmaydi.",
                "example": "my_list = [1, 2, 3]; my_list.append(4)  # Works\nmy_tuple = (1, 2, 3); my_tuple.append(4)  # Error"
            },
            {
                "question": "Python'da comment qanday yoziladi?",
                "options": ["A) /* comment */", "B) // comment", "C) # comment", "D) -- comment"],
                "correct": "C",
                "explanation": "Python'da bir qatorlik kommentariyalar # belgisi bilan yoziladi.",
                "example": "# Bu bir qatorlik kommentariya"
            },
            {
                "question": "Quyidagi kodning natijasi nima?\n\nx = [1, 2, 3]\nprint(x[-1] * 2)",
                "options": ["A) 2", "B) 6", "C) [3, 3]", "D) Error"],
                "correct": "B",
                "explanation": "Python'da -1 indeksi oxirgi elementni bildiradi. x[-1] = 3, 3 * 2 = 6.",
                "example": "list = [10, 20, 30]; print(list[-2])  # 20"
            }
        ],
        "middle": [
            {
                "question": "Python'da OOP nima?",
                "options": ["A) Object Oriented Programming", "B) Online Operating Protocol", "C) Open Object Package", "D) None of the above"],
                "correct": "A",
                "explanation": "OOP - Object Oriented Programming, ob'ektlar va ularning o'zaro munosabatlariga asoslangan dasturlash paradigmasi.",
                "example": "class Car:\n    def __init__(self, model):\n        self.model = model"
            }
        ],
        "senior": [],
        "expert": []
    },
    "javascript": {
        "junior": [
            {
                "question": "JavaScript'da o'zgaruvchi e'lon qilish uchun qaysi kalit so'z ishlatiladi?",
                "options": ["A) var", "B) let", "C) const", "D) Hammasi"],
                "correct": "D",
                "explanation": "JavaScript'da var, let va const kalit so'zlari bilan o'zgaruvchi e'lon qilish mumkin.",
                "example": "var a = 1;\nlet b = 2;\nconst c = 3;"
            }
        ],
        "middle": [],
        "senior": [],
        "expert": []
    }
}

topics = {
    "python": "🐍 Python",
    "javascript": "🌐 JavaScript",
    "cpp": "⚙️ C / C++",
    "java": "☕ Java",
    "rustgo": "🦀 Rust / Go",
    "database": "🗄️ Ma'lumotlar bazasi",
    "web": "🌍 Web",
    "devops": "🐳 DevOps",
    "algorithms": "🧠 Algoritmlar",
    "security": "🔐 Kiberxavfsizlik",
    "mobile": "📱 Mobile",
    "cloud": "☁️ Cloud"
}

levels = {
    "junior": "🟢 Junior",
    "middle": "🟡 Middle",
    "senior": "🔴 Senior",
    "expert": "⚫ Expert"
}

level_scores = {
    "junior": 10,
    "middle": 15,
    "senior": 25,
    "expert": 40
}

developer_levels = [
    {"name": "Trainee", "min": 0, "max": 199, "emoji": "👶"},
    {"name": "Junior", "min": 200, "max": 599, "emoji": "🟢"},
    {"name": "Middle", "min": 600, "max": 1499, "emoji": "🟡"},
    {"name": "Senior", "min": 1500, "max": 2999, "emoji": "🔴"},
    {"name": "Tech Lead", "min": 3000, "max": 5999, "emoji": "⚫"},
    {"name": "Architect", "min": 6000, "max": float('inf'), "emoji": "🏆"}
]
