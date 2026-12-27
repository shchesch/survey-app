import random
from tkinter import *
from tkinter import messagebox

root = Tk()
root.title('Турнир знатоков - Опросник')
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
#Так чтобы любой экран подходил(не проверенно)
window_width = max(800, int(screen_width * 0.55))
window_height = max(620, int(screen_height * 0.62))
root.geometry(f'{window_width}x{window_height}')
root.minsize(720, 560) #чтобы кнопки влезали и тд да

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
BTN_SKIP = '#6c757d'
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
#подстраховка иконки :)
try:
    root.iconbitmap(default='favicon.ico')
except:
    pass

questions = [
    {   # 1-вопрос
        "question": "Какие народы проживают в Ямало-Ненецком автономном округе, Ненецком автономном округе, районах Архангельской области, Красноярском крае, Ханты-Мансийском автономном округе, Республике Коми?",
        "options": ["Ненцы", "Абазины", "Ханты", "Чуванцы"],
        "answer": 0,
        "explanation": 'Проживание ненцев сразу в нескольких регионах севера России объясняется сочетанием исторического расселения на восток,'
        ' кочевого образа жизни (оленеводства и охоты) и современных административных границ, которые разрезали единые природные зоны.'
    },
    {   # 2-вопрос
        "question": "От какого слова исходит название народа Бесермя́не?",
        "options": ["Бастурма", "Басурманин, мусульманин", "Дурманить", "Бисер"],
        "answer": 1,
        "explanation": 'Название народа Бесермяне образовалось по причине того что он был с южным(казанским) происхождением, в отличие от своих соседей.'
    },
    {   # 3-вопрос
        "question": "Какое самое популярное блюдо у Нанайцев?",
        "options": ["Борщ", "Люля-кебаб", "Пастуший пирог", "Тала"],
        "answer": 3,
        "explanation": 'Тала — это главное национальное блюдо нанайцев из сырой свежей рыбы (чаще всего сазана, щуки или ленка),'
        ' нарезанной тонкими ломтиками или соломкой и заправленной солью, перцем, луком, уксусом и растительным маслом.'
    },
    {   # 4-вопрос
        "question": "Сколько всего народов живёт в Российской Федерации?",
        "options": ["Около 100", "Свыше 300", "Около 200", "Около 300"],
        "answer": 2,
        "explanation": 'Россия — одно из самых многонациональных государств мира;'
        ' по данным Всероссийских переписей населения, на её территории проживает более 190 (около 200) народов и этнических групп.'
    },
    {   # 5-вопрос
        "question": "Самый малочисленный народ Российской Федерации?",
        "options": ["Эскимосы", "Курмандж", "Сету", "Греки-урумы"],
        "answer": 3,
        "explanation": 'По данным последней Всероссийской переписи населения (2020–2021 годов),'
        ' греки-урумы (тюркоязычные греки) имеют самую маленькую зафиксированную численность в России — всего 1 человек.'
    },
    {   # 6-вопрос
        "question": "К какой языковой семье или группе относится кетский язык (единственный доживший до наших дней представитель енисейской языковой семьи)?",
        "options": ["Финно-угорская группа", "Изолят", "Тюркская группа", "Тунгусо-маньчжурская группа"],
        "answer": 1,
        "explanation": 'Кетский язык называют языком-изолятом, потому что у него нет доказанного родства с соседними языками Сибири.'
    },
    {   # 7-вопрос
        "question": "Кутх — это дух-ворон в палеоазиатской мифологии коренных народов Дальнего Востока России. Какой из данных народов верит в этот миф?",
        "options": ["Нивхи","Тазы","Чукчи","Вепсы"],
        "answer": 2,
        "explanation": "Чукчи ведь это народ Дальнего Востока России. Мифы про Кутха объясняли появление мира."
    },
    {   # 8-вопрос
        "question": "Какой миф зародился на территории Западной Сибири?",
        "options": ["старуха-солнце","Кутх","Бык Зимы","Ульгень"],
        "answer": 0,
        "explanation": "Старуха-солнце по причине язычества народов Западной Сибири."
    },
    {   # 9-вопрос
        "question": "По какой причине почти все малые народы Российской Федерации употребляют рыбий жир?",
        "options": ["выживание в суровом климате, защита от авитаминоза и восполнение энергии","богатый вкус и кулинария с использованием рыбьего жира","лёгкий обмен с другими народами","знак статуса"],
        "answer": 0,
        "explanation": "Выживание в суровом климате, защита от авитаминоза и восполнение энергии. Ведь они жили в не развитой цивилизации, без доступа к современным пищевым добавкам."
    },
    {   # 10-вопрос
        "question": "Какой малочисленный народ России традиционно проживает на Чукотке и известен оленеводством и морским зверобойным промыслом?",
        "options": ["Чум","Юрта","Иглу","Яранга"],
        "answer": 3,
        "explanation": "Слово «яранга» происходит от чукотского слова яраӈы, которое буквально переводится как «дом» или «жилище»."
    },
]

# переменные опроса
score = 0
selected_option = -1
user_answers = {}          # словарь и чтобы не было путаницы в порядке вопросах
shuffled_options = {}      # словарь {номер_вопроса: [перемешанные индексы вариантов]}
question_queue = []        # очередь вопроса
queue_pos = 0              # какой сейчас вопрос
skipped_list = []          # кол-во скипов вопросов
is_solving_skipped = False # флаг: решаем ли мы сейчас второй круг (пропущенные вопросы)
review_mode = False
review_index = 0 

# виджеты для стартового экрана и экрана с пропущенными вопросами
title_label = Label(main_container, text="", font=('Consolas', 19, 'bold'), bg=BG_MAIN, fg=BTN_ACCENT, justify="center")
subtitle_label = Label(main_container, text="", font=('Consolas', 12), bg=BG_MAIN, fg=QUESTION_COLOR, wraplength=window_width - 100, justify="center")
# счетчик вопросов
progress_label = Label(main_container, text="", font=('Consolas', 14, 'bold'), bg=BG_MAIN, fg=BTN_ACCENT, anchor='w')

# сам вопрос
question_label = Label( main_container, text="", font=('Consolas', 13, 'bold'), bg=BG_MAIN, fg=QUESTION_COLOR, wraplength=window_width - 110, justify="left", anchor='w')
panel = Frame(main_container, bg=BG_MAIN)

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
    
    dot_label = Label(inner_frame, text="○", font=('Consolas', 14, 'bold'), bg=CARD_BG, fg=SUBTEXT_COLOR)
    dot_label.pack(side='left', padx=(0, 12))
    
    text_label = Label(inner_frame, text="", font=('Consolas', 12), bg=CARD_BG, fg=TEXT_CARD, anchor='w')
    text_label.pack(side='left', fill='x', expand=True)

    info_btn = Label(inner_frame, text="?", font=('Consolas', 11, 'bold'), bg=CORRECT_BORDER, fg='#1b4332', padx=7, pady=1, cursor='hand2')
    exp_label = Label(border_frame, text="", font=('Consolas', 10), bg='#143326', fg='#d8f3dc', wraplength=window_width - 130, justify='left', anchor='w', padx=15, pady=8)
    
    card_dict = {'border': border_frame, 'inner': inner_frame, 'dot': dot_label, 'text': text_label, 'info_btn': info_btn, 'exp_label': exp_label}
    cards.append(card_dict)
    
    interactive_widgets = [border_frame, inner_frame, dot_label, text_label]

    # при наведении на кнопку
    def on_enter(event, idx=i, w_list=[inner_frame, dot_label, text_label]):
        if not review_mode and selected_option != idx:
            animate_bg(w_list, CARD_BG, CARD_HOVER)
    # при ненаведении на кнопку :)      
    def on_leave(event, idx=i, w_list=[inner_frame, dot_label, text_label]):
        if not review_mode and selected_option != idx:
            animate_bg(w_list, CARD_HOVER, CARD_BG)
    for w in interactive_widgets:
        w.bind("<Button-1>", lambda e, idx=i: select_card(idx))
        w.bind("<Enter>", on_enter)
        w.bind("<Leave>", on_leave)

# сам кастом всех кнопок и не только
class GhostButton(Canvas):
    def __init__(self, parent, text, command, accent=BTN_ACCENT, width=200, height=44, radius=10):
        super().__init__(parent, width=width, height=height, bg=BG_MAIN, highlightthickness=0, cursor='hand2')
        self.command = command
        self.accent = accent
        self.progress = 0.0
        self.target = 0.0
        self.anim_id = None

        x1, y1, x2, y2 = 2, 2, width - 2, height - 2
        points = [
            x1+radius, y1, x2-radius, y1, x2, y1, x2, y1+radius,
            x2, y2-radius, x2, y2, x2-radius, y2, x1+radius, y2,
            x1, y2, x1, y2-radius, x1, y1+radius, x1, y1
        ]
        self.rect = self.create_polygon(points, smooth=True, fill=BG_MAIN, outline=self.accent, width=2)
        self.text_id = self.create_text(width // 2, height // 2, text=text, font=('Consolas', 11, 'bold'), fill=self.accent)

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
        fill_color = interpolate_color(BG_MAIN, self.accent, self.progress)
        text_color = interpolate_color(self.accent, '#ffffff', self.progress)
        self.itemconfig(self.rect, fill=fill_color)
        self.itemconfig(self.text_id, fill=text_color)
    def set_text(self, new_text):
        self.itemconfig(self.text_id, text=new_text)
    def set_command(self, new_command):
        self.command = new_command

bottom_bar = Frame(main_container, bg=BG_MAIN)
#кнопочки
start_btn = GhostButton(bottom_bar, text="Начать турнир", command=lambda: start_quiz(), width=230)
skip_btn = GhostButton(bottom_bar, text="Пропустить →", command=lambda: skip_question(), accent=BTN_SKIP, width=180)
next_btn = GhostButton(bottom_bar, text="Ответить", command=lambda: next_question(), width=200)
review_btn = GhostButton(bottom_bar, text="Показать ответы", command=lambda: start_review(), width=210)
solve_skipped_btn = GhostButton(bottom_bar, text="К пропущенным", command=lambda: start_skipped_round(), width=220)
prev_rev_btn = GhostButton(bottom_bar, text="← Назад", command=lambda: change_review(-1), width=140)
back_res_btn = GhostButton(bottom_bar, text="К итогам", command=lambda: show_results(), width=150)
next_rev_btn = GhostButton(bottom_bar, text="Вперёд →", command=lambda: change_review(1), width=140)

#вспомогательная функция-уборщик: прячет вообще всё с экрана перед отрисовкой нового экрана
def hide_all_widgets():
    for w in [title_label, subtitle_label, progress_label, question_label, panel, bottom_bar]:
        w.pack_forget()
    for btn in [start_btn, skip_btn, next_btn, review_btn, solve_skipped_btn, prev_rev_btn, back_res_btn, next_rev_btn]:
        btn.pack_forget()

# ГЛАВНЫЙ ЭКРАН ПРИВЕСТВИЯ
def show_start_screen():
    hide_all_widgets()
    title_label.config(text="Турнир знатоков\nТема: «Народы и единство»")
    subtitle_label.config(
    text=f"Добро пожаловать! Вас ждёт {len(questions)} вопросов о культуре, традициях и единстве народов России.\n\n"
    f"Если вопрос покажется сложным — нажмите «Пропустить», чтобы вернуться к нему в конце."
    )
    title_label.pack(pady=(65, 18))
    subtitle_label.pack(padx=45, pady=(0, 25))
    bottom_bar.pack(pady=18)
    start_btn.pack()

# ВОПРОСЫ И ИХ ЛОГИКА + КНОПКА СКИПА
def start_quiz():
    global score, user_answers, shuffled_options, question_queue, queue_pos, skipped_list, is_solving_skipped, review_mode
    score = 0
    user_answers = {}
    shuffled_options = {}

    # Для каждого вопроса создаем случайный порядок 4 вариантов ответа
    for idx in range(len(questions)):
        order = [0, 1, 2, 3]
        random.shuffle(order)
        shuffled_options[idx] = order

    question_queue = list(range(len(questions)))
    random.shuffle(question_queue)  # перемешиваем порядок самих вопросов
    queue_pos = 0
    skipped_list = []
    is_solving_skipped = False
    review_mode = False
    load_question()

# загрузка текущего вопроса
def load_question():
    global selected_option, review_mode
    review_mode = False
    selected_option = -1
    update_cards_ui()
    hide_all_widgets()
    q_idx = question_queue[queue_pos]
    q_data = questions[q_idx]

    if is_solving_skipped:
        progress_label.config(text=f"Пропущенный вопрос ({queue_pos + 1} из {len(question_queue)}):", fg='#d97706')
    else:
        progress_label.config(text=f"Вопрос {queue_pos + 1} из {len(questions)}:", fg=BTN_ACCENT)

    question_label.config(text=f"• {q_data['question']}", justify="left", anchor='w')
    order = shuffled_options[q_idx]
    for i in range(4):
        real_opt_idx = order[i]
        cards[i]['text'].config(text=q_data["options"][real_opt_idx])

    progress_label.pack(fill='x', padx=25, pady=(20, 8))
    question_label.pack(fill='x', expand=False, padx=(50, 35), pady=(0, 15))
    panel.pack(fill='both', expand=True, padx=25)
    bottom_bar.pack(pady=18)

    if not (is_solving_skipped and len(question_queue) == 1):
        skip_btn.pack(side='left', padx=8)

    next_btn.set_text("Ответить")
    next_btn.set_command(next_question)
    next_btn.pack(side='left', padx=8)

# кнопка "Пропустить"
def skip_question():
    q_idx = question_queue[queue_pos]
    if q_idx not in skipped_list:
        skipped_list.append(q_idx)  # запоминаем номер пропущенного вопроса
    advance_queue()  

# проверка, выбрал ли пользователь варинт ответа
def next_question():
    global score
    if selected_option == -1:
        messagebox.showwarning("Внимание", "Выберите один из вариантов ответа или нажмите «Пропустить»!")
        return
    q_idx = question_queue[queue_pos]
    real_chosen = shuffled_options[q_idx][selected_option]
    user_answers[q_idx] = real_chosen

    if real_chosen == questions[q_idx]["answer"]:
        score += 1
    if q_idx in skipped_list:
        skipped_list.remove(q_idx)
    advance_queue()

#логика, что делать дальше: грузить следующий вопрос,пропущенные вопросы или показать итоги
def advance_queue():
    global queue_pos
    queue_pos += 1
    if queue_pos < len(question_queue):
        load_question()        # еще есть вопросы в текущей очереди
    elif len(skipped_list) > 0:
        show_skipped_prompt()  # очередь кончилась, но остались пропущенные!
    else:
        show_results()  # всё решено, идем к результатам

# Напоминание о пропущенных вопросах
def show_skipped_prompt():
    hide_all_widgets()
    title_label.config(text="Остались пропущенные вопросы!")
    subtitle_label.config(
    text=f"Вы пропустили вопросов: {len(skipped_list)}.\n"
    f"Вернитесь к ним и дайте ответ, чтобы завершить турнир и узнать результат."
    )
    title_label.pack(pady=(70, 18))
    subtitle_label.pack(padx=45, pady=(0, 25))
    bottom_bar.pack(pady=18)
    solve_skipped_btn.pack()

# запускает новый круг только по пропущенным вопросам
def start_skipped_round():
    global question_queue, queue_pos, is_solving_skipped
    question_queue = list(skipped_list)
    queue_pos = 0
    is_solving_skipped = True
    load_question()

# РЕЗУЛЬТАТЫ
def show_results():
    global review_mode
    review_mode = False
    hide_all_widgets()
    percent = round((score / len(questions)) * 100)

    if percent == 100:
        rank_text = "🏆 Абсолютный знаток! Вы блестяще знаете народы и культуру России!"
    elif percent >= 75:
        rank_text = "🌟 Отличный результат! Вы хорошо разбираетесь в теме, но есть пара тонкостей."
    elif percent >= 50:
        rank_text = "👍 Неплохо! Базовые знания есть, загляните в разбор ответов, чтобы узнать больше."
    else:
        rank_text = "📚 Хорошая попытка! Нажмите «Показать ответы» и почитайте пояснения — там много интересного."

    question_label.config(
        text=f"Турнир окончен!\n\nВаш результат: {score} из {len(questions)} ({percent}%)\n\n{rank_text}", justify="center", anchor='center')
    question_label.pack(fill='both', expand=True, padx=25)

    bottom_bar.pack(pady=18)
    next_btn.set_text("Пройти заново")
    next_btn.set_command(show_start_screen)
    next_btn.pack(side='left', padx=8)
    review_btn.pack(side='left', padx=8)

# РАЗБОР ДЕМКИ - ОШИБКИ(ЕСЛИ ЕСТЬ)
def start_review():
    global review_mode, review_index
    review_mode = True
    review_index = 0
    hide_all_widgets()
    progress_label.pack(fill='x', padx=25, pady=(20, 8))
    question_label.pack(fill='x', expand=False, padx=(50, 35), pady=(0, 15))
    panel.pack(fill='both', expand=True, padx=25)
    bottom_bar.pack(pady=18)
    prev_rev_btn.pack(side='left', padx=6)
    back_res_btn.pack(side='left', padx=6)
    next_rev_btn.pack(side='left', padx=6)
    render_review_question()

# плашка с пояснением "?"
def toggle_explanation(card, exp_text):
    if card['exp_label'].winfo_ismapped():
        card['exp_label'].pack_forget()
        card['info_btn'].config(text="?")
    else:
        card['exp_label'].config(text=f'💡 {exp_text}')
        card['exp_label'].pack(fill='x')
        card['info_btn'].config(text='▲')

# краски для верных/неверных ответов
def render_review_question():
    q_data = questions[review_index]
    correct_idx = q_data["answer"]
    user_idx = user_answers.get(review_index, -1)
    is_correct = (user_idx == correct_idx)
    status_text = "Верно ✔" if is_correct else "Ошибка ✖"
    status_color = "#2b8a3e" if is_correct else "#c92a2a"
    progress_label.config(
    text=f"Разбор: Вопрос {review_index + 1} из {len(questions)}  [{status_text}]", fg=status_color)
    question_label.config(
    text=f"• {q_data['question']}", justify="left", anchor='w')
    order = shuffled_options[review_index]
    for i, card in enumerate(cards):
        real_opt_idx = order[i]  # реальный индекс варианта на этой карточке
        card['text'].config(text=q_data["options"][real_opt_idx])
        card['border'].config(cursor='arrow')
        card['info_btn'].pack_forget()
        card['exp_label'].pack_forget()
        card['info_btn'].config(text='?')

        if real_opt_idx == correct_idx:
            card['border'].config(bg=CORRECT_BORDER)
            card['inner'].config(bg=CORRECT_BG)
            card['dot'].config(text="✔", fg="#69db7c", bg=CORRECT_BG)
            card['text'].config(bg=CORRECT_BG)
            exp_text = q_data.get('explanation', "Пояснения не было добавлено для этого вопроса.")
            card['info_btn'].pack(side='right', padx=(10, 0))
            card['info_btn'].bind("<Button-1>", lambda e, c=card, t=exp_text: toggle_explanation(c, t))
        elif real_opt_idx == user_idx and user_idx != correct_idx:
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
#перенос текста от размера экрана
def on_window_resize(event):
    if event.widget == root:
        new_wrap = event.width - 120
        if new_wrap > 300:
            question_label.config(wraplength=new_wrap)
            subtitle_label.config(wraplength=new_wrap)
            for card in cards:
                card['exp_label'].config(wraplength=new_wrap - 30)
root.bind("<Configure>", on_window_resize)

#запускаем программу со стартового экрана приветствия
show_start_screen()
root.mainloop()