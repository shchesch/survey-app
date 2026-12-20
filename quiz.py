from tkinter import *
from tkinter import messagebox

root = Tk()
root.title('Турнир знатоков - Опросник')
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
window_width = screen_width // 2
window_height = screen_height // 2
root.geometry(f'{window_width}x{window_height}')


# читай переменные и поймёшь
BG_MAIN = '#ede9f7'
QUESTION_COLOR = '#1f192e'
CARD_BG = '#2d2640'
CARD_HOVER = '#3c3354'
CARD_SELECTED = '#4c2c85'
BORDER_DEFAULT = '#483d66'
BORDER_ACTIVE = '#9d4edd'
# цвета для ответов
CORRECT_BG = '#1b4332'    
CORRECT_BORDER = '#40c057' 
WRONG_BG = '#4a1c24'       
WRONG_BORDER = '#fa5252' 

TEXT_CARD = '#ffffff'
SUBTEXT_COLOR = '#b8a9d9'

BTN_ACCENT = '#7b2cbf'
WINDOW_BORDER_OUTER = '#9d4edd'
WINDOW_BORDER_INNER = '#d8ccf2'

# рамка окна
outer_frame = Frame(root, bg=WINDOW_BORDER_OUTER, padx=2, pady=2)
outer_frame.pack(fill='both', expand=True, padx=10, pady=10)
inner_frame_win = Frame(outer_frame, bg=WINDOW_BORDER_INNER, padx=2, pady=2)
inner_frame_win.pack(fill='both', expand=True)
main_container = Frame(inner_frame_win, bg=BG_MAIN)
main_container.pack(fill='both', expand=True)
root.config(bg=BG_MAIN)

try:
    root.iconbitmap(default='favicon.ico')
except:
    pass

questions = [
    {
        "question": "Какие народы проживают в Ямало-Ненецком автономном округе, Ненецком автономном округе, районах Архангельской области, Красноярском крае, Ханты-Мансийском автономном округе, Республике Коми?",
        "options": ["Ненцы", "Абазины", "Ханты", "Чуванцы"],
        "answer": 0,
        "explanation": 'Европейские ненцы живут в Ненецком автономном округе Архангельской области'
        ', а сибирские — в Ямало-Ненецком автономном округе и на Таймыре (Красноярский край).'
    },
    {
        "question": "От какого слова исходит название народа Бесермя́не?",
        "options": ["Бастурма", "Басурманин, мусульманин", "Дурманить", "Бисер"],
        "answer": 1,
        "explanation": 'Самоназвание «бесерман», как и русское слово «басурманин»,'
        ' восходит через тюркские языки к арабскому слову со значением «мусульманин».'
        ' Так в XIV–XV веках на Руси называли часть населения бывшей Волжской Булгарии и Казанского ханства,'
        ' откуда предки бесермян переселились на север.'
    },
    {
        "question": "Какое самое популярное блюдо у Нанайцев?",
        "options": ["Борщ", "Люля-кебаб", "Пастуший пирог", "Тала"],
        "answer": 3,
        "explanation": ' Тала — это главное национальное блюдо нанайцев из сырой свежей рыбы (чаще всего сазана, щуки или ленка),'
        ' нарезанной тонкими ломтиками или соломкой и заправленной солью, перцем, луком, уксусом и растительным маслом.'
    },
    {
        "question": "Сколько всего народов живёт в Российской Федерации?",
        "options": ["Около 100", "Свыше 300", "Около 200", "Около 300"],
        "answer": 2,
        "explanation": 'Россия — одно из самых многонациональных государств мира;'
        ' по данным Всероссийских переписей населения, на её территории проживает более 190 (около 200) народов и этнических групп.'
    },
    {
        "question": "Самый малочисленный народ Российской Федерации?",
        "options": ["Эскимосы", "Курмандж", "Сету", "Греки-урумы"],
        "answer": 3,
        "explanation": 'По данным последней Всероссийской переписи населения (2020–2021 годов),'
        ' греки-урумы (тюркоязычные греки) имеют самую маленькую зафиксированную численность в России — всего 1 человек.'
    },
    {
        "question": "Какой народ называет себя в переводе на русский «настоящие люди»?",
        "options": ["Чукчи", "Тазы", "Нанайцы", "Аварцы"],
        "answer": 0,
        "explanation": 'Самоназвание чукчей — лыгъоравэтльат (луораветланы), что в переводе с чукотского языка буквально означает «настоящие люди».'
    },
]

current_q = 0
score = 0
selected_option = -1
user_answers = [] 
review_mode = False
review_index = 0 

# счетчик вопросов
progress_label = Label(
    main_container,
    text="",
    font=('Consolas', 14, 'bold'),
    bg=BG_MAIN,
    fg=BTN_ACCENT,
    anchor='w'
)
progress_label.pack(fill='x', padx=25, pady=(20, 8))

# сам вопрос
question_label = Label(
    main_container,
    text="",
    font=('Consolas', 14, 'bold'),
    bg=BG_MAIN,
    fg=QUESTION_COLOR,
    wraplength=window_width - 110,
    justify="left",
    anchor='w'
)
question_label.pack(fill='x', padx=(50, 35), pady=(0, 15))
panel = Frame(main_container, bg=BG_MAIN)
panel.pack(fill='both', expand=True, padx=25)
# сложно кароче. делаем плавность перехода цветов
def interpolate_color(hex1, hex2, progress):
    r1, g1, b1 = int(hex1[1:3], 16), int(hex1[3:5], 16), int(hex1[5:7], 16)
    r2, g2, b2 = int(hex2[1:3], 16), int(hex2[3:5], 16), int(hex2[5:7], 16)
    r = int(r1 + (r2 - r1) * progress)
    g = int(g1 + (g2 - g1) * progress)
    b = int(b1 + (b2 - b1) * progress)
    return f'#{r:02x}{g:02x}{b:02x}'

def animate_bg(widgets, start_hex, end_hex, step=0, steps=6):
    if step > steps:
        return
    color = interpolate_color(start_hex, end_hex, step / steps)
    for w in widgets:
        try:
            w.config(bg=color)
        except TclError:
            pass
    root.after(15, animate_bg, widgets, start_hex, end_hex, step + 1, steps)
# карты таро или же варианты
cards = []
def select_card(index):
    global selected_option
    if review_mode:
        return
    selected_option = index
    update_cards_ui()

def update_cards_ui():
    for i, card in enumerate(cards):
        card['info_btn'].pack_forget()
        card['exp_label'].pack_forget()
        is_selected = (i == selected_option)
        bg_target = CARD_SELECTED if is_selected else CARD_BG
        border_target = BORDER_ACTIVE if is_selected else BORDER_DEFAULT
        dot_symbol = "◉" if is_selected else "○"
        dot_color = '#e0aaff' if is_selected else SUBTEXT_COLOR

        card['border'].config(bg=border_target, cursor='hand2')
        card['inner'].config(bg=bg_target)
        card['dot'].config(text=dot_symbol, fg=dot_color, bg=bg_target)
        card['text'].config(bg=bg_target)

for i in range(4):
    border_frame = Frame(panel, bg=BORDER_DEFAULT, padx=2, pady=2, cursor='hand2')
    border_frame.pack(fill='x', pady=5)
    
    inner_frame = Frame(border_frame, bg=CARD_BG, padx=15, pady=9)
    inner_frame.pack(fill='both', expand=True)
    
    dot_label = Label(
        inner_frame, text="○", font=('Consolas', 14, 'bold'),
        bg=CARD_BG, fg=SUBTEXT_COLOR
    )
    dot_label.pack(side='left', padx=(0, 12))
    
    text_label = Label(
        inner_frame, text="", font=('Consolas', 12), bg=CARD_BG, fg=TEXT_CARD, anchor='w')
    text_label.pack(side='left', fill='x', expand=True)

    info_btn = Label(inner_frame, text="", font=('Consolas', 11, 'bold'),bg=CORRECT_BORDER, fg='#1b4332', padx=7, pady=1, cursor='hand2')
    exp_label = Label(border_frame, text="?", font=('Consolas', 10), bg='#143326', fg='#d8f3dc',
                        wraplength=window_width - 130, justify='left', anchor='w', padx=15, pady=8)
    
    
    card_dict = {'border': border_frame, 'inner': inner_frame, 'dot': dot_label, 'text': text_label,
                  'info_btn': info_btn, 'exp_label': exp_label}
    cards.append(card_dict)
    
    interactive_widgets = [border_frame, inner_frame, dot_label, text_label]
    #при наведении на кнопку
    def on_enter(event, idx=i, w_list=[inner_frame, dot_label, text_label]):
        if not review_mode and selected_option != idx:
            animate_bg(w_list, CARD_BG, CARD_HOVER)
    #при ненаведении на кнопку :)      
    def on_leave(event, idx=i, w_list=[inner_frame, dot_label, text_label]):
        if not review_mode and selected_option != idx:
            animate_bg(w_list, CARD_HOVER, CARD_BG)

    for w in interactive_widgets:
        w.bind("<Button-1>", lambda e, idx=i: select_card(idx))
        w.bind("<Enter>", on_enter)
        w.bind("<Leave>", on_leave)

#немного кастома для кнопочек
class GhostButton(Canvas):
    def __init__(self, parent, text, command, width=210, height=44, radius=10):
        super().__init__(
            parent, width=width, height=height, 
            bg=BG_MAIN, highlightthickness=0, cursor='hand2'
        )
        self.command = command
        self.progress = 0.0
        self.target = 0.0
        self.anim_id = None

        x1, y1, x2, y2 = 2, 2, width - 2, height - 2
        points = [
            x1+radius, y1, x2-radius, y1, x2, y1, x2, y1+radius,
            x2, y2-radius, x2, y2, x2-radius, y2, x1+radius, y2,
            x1, y2, x1, y2-radius, x1, y1+radius, x1, y1
        ]
        self.rect = self.create_polygon(
            points, smooth=True, fill=BG_MAIN, outline=BTN_ACCENT, width=2
        )
        self.text_id = self.create_text(
            width // 2, height // 2, text=text,
            font=('Consolas', 11, 'bold'), fill=BTN_ACCENT
        )

        self.bind("<Enter>", lambda e: self.animate_to(1.0))
        self.bind("<Leave>", lambda e: self.animate_to(0.0))
        self.bind("<Button-1>", lambda e: self.command())

    def animate_to(self, target):
        self.target = target
        if self.anim_id is None:
            self._step()

    def _step(self):
        speed = 0.15
        if abs(self.target - self.progress) <= speed:
            self.progress = self.target
            self._update_visuals()
            self.anim_id = None
        else:
            self.progress += speed if self.target > self.progress else -speed
            self._update_visuals()
            self.anim_id = self.after(15, self._step)

    def _update_visuals(self):
        fill_color = interpolate_color(BG_MAIN, BTN_ACCENT, self.progress)
        text_color = interpolate_color(BTN_ACCENT, '#ffffff', self.progress)
        self.itemconfig(self.rect, fill=fill_color)
        self.itemconfig(self.text_id, fill=text_color)

    def set_text(self, new_text):
        self.itemconfig(self.text_id, text=new_text)
    def set_command(self, new_command):
        self.command = new_command

bottom_bar = Frame(main_container, bg=BG_MAIN)
bottom_bar.pack(pady=18)

# кнопочки
next_btn = GhostButton(bottom_bar, text="Ответить", command=lambda: next_question(), width=210)
next_btn.pack(side='left', padx=8)
review_btn = GhostButton(bottom_bar, text="Показать ответы", command=lambda: start_review(), width=210)
prev_rev_btn = GhostButton(bottom_bar, text="← Назад", command=lambda: change_review(-1), width=140)
back_res_btn = GhostButton(bottom_bar, text="К итогам", command=lambda: show_results(), width=150)
next_rev_btn = GhostButton(bottom_bar, text="Вперёд →", command=lambda: change_review(1), width=140)

# счет правильных вопросов
def load_question():
    global selected_option, review_mode
    review_mode = False
    selected_option = -1
    update_cards_ui()
    q_data = questions[current_q]
    
    progress_label.config(text=f"Вопрос {current_q + 1} из {len(questions)}:", fg=BTN_ACCENT)
    question_label.config(
        text=f"• {q_data['question']}",
        justify="left",
        anchor='w'
    )
    for i in range(4):
        cards[i]['text'].config(text=q_data["options"][i])
#показ результатов
def show_results():
    global review_mode
    review_mode = False
    
    progress_label.pack_forget()
    panel.pack_forget()
    prev_rev_btn.pack_forget()
    back_res_btn.pack_forget()
    next_rev_btn.pack_forget()
    
    percent = round((score / len(questions)) * 100)
    question_label.config(
        text=f"Турнир окончен!\n\nВаш результат: {score} из {len(questions)} ({percent}%)",
        justify="center",
        anchor='center'
    )
    question_label.pack(fill='both', expand=True, padx=25)
    
    next_btn.set_text("Пройти заново")
    next_btn.set_command(restart_quiz)
    next_btn.pack(side='left', padx=8)
    review_btn.pack(side='left', padx=8)
#переключение интерфейса ответов
def start_review():
    global review_mode, review_index
    review_mode = True
    review_index = 0
    question_label.pack_forget()
    bottom_bar.pack_forget()
    next_btn.pack_forget()
    review_btn.pack_forget()
    progress_label.pack(fill='x', padx=25, pady=(20, 8))
    question_label.pack(fill='x', expand=False, padx=(50, 35), pady=(0, 15))
    panel.pack(fill='both', expand=True, padx=25)
    bottom_bar.pack(pady=18)
    prev_rev_btn.pack(side='left', padx=6)
    back_res_btn.pack(side='left', padx=6)
    next_rev_btn.pack(side='left', padx=6)
    render_review_question()
# раскрашивает правильные/неправльные ответы
def toggle_explanation(card, exp_text):
    if card['exp_label'].winfo_ismapped():
        card['exp_label'].pack_forget()
        card['info_btn'].config(tex="?")
    else:
        card['exp_label'].config(text=f'💡{exp_text}')
        card['exp_label'].pack(fill='x')
        card['info_btn'].config(text='▲')

def render_review_question():
    q_data = questions[review_index]
    correct_idx = q_data["answer"]
    user_idx = user_answers[review_index]
    is_correct = (user_idx == correct_idx)
    status_text = "Верно ✔" if is_correct else "Ошибка ✖"
    status_color = "#2b8a3e" if is_correct else "#c92a2a"
    progress_label.config(
        text=f"Разбор: Вопрос {review_index + 1} из {len(questions)}  [{status_text}]",
        fg=status_color
    )
    question_label.config(
        text=f"• {q_data['question']}",
        justify="left",
        anchor='w'
    )
    for i, card in enumerate(cards):
        card['text'].config(text=q_data["options"][i])
        card['border'].config(cursor='arrow')
        card['info_btn'].pack_forget()
        card['exp_label'].pack_forget()
        card['info_btn'].config(text='?')
        if i == correct_idx:
            card['border'].config(bg=CORRECT_BORDER)
            card['inner'].config(bg=CORRECT_BG)
            card['dot'].config(text="✔", fg="#69db7c", bg=CORRECT_BG)
            card['text'].config(bg=CORRECT_BG)
            exp_text = q_data.get('explanation', "Пояснения не было добавленно для этого вопроса.")
            card['info_btn'].pack(side='right', padx=(10, 0))
            card['info_btn'].bind("<Button-1>", lambda e, c=card, t=exp_text: toggle_explanation(c, t))
        elif i == user_idx and user_idx != correct_idx:
            card['border'].config(bg=WRONG_BORDER)
            card['inner'].config(bg=WRONG_BG)
            card['dot'].config(text="✖", fg="#ff8787", bg=WRONG_BG)
            card['text'].config(bg=WRONG_BG)
        else:
            card['border'].config(bg=BORDER_DEFAULT)
            card['inner'].config(bg=CARD_BG)
            card['dot'].config(text="○", fg=SUBTEXT_COLOR, bg=CARD_BG)
            card['text'].config(bg=CARD_BG)
#мини логика чтобы листать вопросы
def change_review(delta):
    global review_index
    if not review_mode:
        return
    new_idx = review_index + delta
    if 0 <= new_idx < len(questions):
        review_index = new_idx
        render_review_question()
#кнопка- начать заново 
def restart_quiz():
    global current_q, score, user_answers, review_mode
    current_q = 0
    score = 0
    user_answers = []
    review_mode = False
    question_label.pack_forget()
    bottom_bar.pack_forget()
    review_btn.pack_forget()
    prev_rev_btn.pack_forget()
    back_res_btn.pack_forget()
    next_rev_btn.pack_forget()
    progress_label.pack(fill='x', padx=25, pady=(20, 8))
    question_label.pack(fill='x', expand=False, padx=(50, 35), pady=(0, 15))
    panel.pack(fill='both', expand=True, padx=25)
    bottom_bar.pack(pady=18)
    next_btn.set_text("Ответить")
    next_btn.set_command(next_question)
    next_btn.pack(side='left', padx=8)
    load_question()
# поймал лоха
def next_question():
    global current_q, score
    if selected_option == -1:
        messagebox.showwarning("Внимание", "Пожалуйста, выберите один из вариантов ответа!")
        return
    user_answers.append(selected_option)
    if selected_option == questions[current_q]["answer"]:
        score += 1
    current_q += 1
    if current_q < len(questions):
        load_question()
    else:
        show_results()

load_question()
root.mainloop()