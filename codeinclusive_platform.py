import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3, hashlib
from datetime import datetime

DB = 'codeinclusive.db'
LESSONS = [
('Python','Знакомство с Python','Python — популярный язык программирования для начинающих. Команды выполняются по порядку. Функция print() выводит информацию на экран.','print("Привет, мир!")','Какая команда выводит текст на экран?','print'),
('Python','Переменные','Переменная хранит значение под определённым именем. Например, name = "Алия".','name = "Алия"\nage = 18\nprint(name)','Как называется действие x = 10?','присваивание'),
('Python','Условия if','Оператор if проверяет условие. Если оно истинно, выполняется вложенный код. Иначе можно использовать else.','age = 20\nif age >= 18:\n    print("Доступ разрешён")','Какое ключевое слово проверяет условие?','if'),
('Python','Циклы','Циклы повторяют действия. Цикл for часто используют вместе с range() для заданного количества повторений.','for i in range(3):\n    print("Привет")','Какой цикл часто используют с range()?','for'),
('HTML','Структура HTML','HTML — язык разметки веб-страниц. Тег h1 создаёт заголовок, p — абзац, a — ссылку.','<h1>Моя страница</h1>\n<p>Привет!</p>','Какой тег создаёт заголовок первого уровня?','h1'),
('HTML','Ссылки','Тег a создаёт ссылку. Адрес указывается в атрибуте href. Тег img добавляет изображение.','<a href="https://example.com">Открыть</a>','Как называется атрибут адреса ссылки?','href'),
('CSS','Основы CSS','CSS отвечает за внешний вид сайта: цвета, размеры, отступы и расположение элементов. color задаёт цвет текста.','p {\n  color: blue;\n  background-color: white;\n}','Какое свойство задаёт цвет текста?','color'),
('CSS','Отступы','margin задаёт внешний отступ, padding — внутренний, border — рамку элемента.','div {\n  margin: 10px;\n  padding: 15px;\n  border: 1px solid gray;\n}','Какое свойство задаёт внутренний отступ?','padding'),
('JavaScript','Знакомство с JavaScript','JavaScript добавляет интерактивность веб-страницам. console.log() выводит данные в консоль.','let message = "Привет!";\nconsole.log(message);','Какая команда выводит данные в консоль?','console.log'),
('JavaScript','Переменные','let объявляет переменную, значение которой можно изменить. const объявляет переменную, которую нельзя переназначить.','let score = 10;\nscore = 15;\nconst language = "JS";','Как объявить переменную, которую нельзя переназначить?','const')]

def db(): return sqlite3.connect(DB)
def ph(s): return hashlib.sha256(s.encode()).hexdigest()
def init_db():
    with db() as c:
        c.execute('CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT, role TEXT, created TEXT)')
        c.execute('CREATE TABLE IF NOT EXISTS lessons(id INTEGER PRIMARY KEY, course TEXT, title TEXT, theory TEXT, example TEXT, question TEXT, answer TEXT)')
        c.execute('CREATE TABLE IF NOT EXISTS progress(user_id INTEGER, lesson_id INTEGER, completed INTEGER DEFAULT 0, score INTEGER DEFAULT 0, completed_at TEXT, UNIQUE(user_id,lesson_id))')
        c.execute('CREATE TABLE IF NOT EXISTS bookmarks(user_id INTEGER, lesson_id INTEGER, PRIMARY KEY(user_id,lesson_id))')
        if not c.execute("SELECT id FROM users WHERE username='admin'").fetchone(): c.execute('INSERT INTO users(username,password,role,created) VALUES(?,?,?,?)',('admin',ph('admin123'),'admin',datetime.now().isoformat(timespec='minutes')))
        if not c.execute('SELECT id FROM lessons LIMIT 1').fetchone(): c.executemany('INSERT INTO lessons(course,title,theory,example,question,answer) VALUES(?,?,?,?,?,?)',LESSONS)

class App:
    PURPLE='#6558d3'; DARK='#20243a'; BG='#f4f6fb'; GREEN='#159b72'
    def __init__(self,root):
        self.r=root; root.title('CodeInclusive — программирование доступно каждому'); root.geometry('1180x750'); root.minsize(950,630)
        self.user=None; self.font=11; self.dark=False; self.style(); self.login()
    def style(self):
        s=ttk.Style(); s.theme_use('clam'); s.configure('Treeview',rowheight=29,font=('Arial',10)); s.configure('Treeview.Heading',font=('Arial',10,'bold')); s.configure('TNotebook.Tab',padding=(14,8))
    def colors(self): return {'bg':'#171a2b' if self.dark else self.BG,'card':'#24283c' if self.dark else 'white','text':'#f1f3fa' if self.dark else '#182230','muted':'#b0b8ca' if self.dark else '#718096'}
    def clear(self):
        for w in self.r.winfo_children(): w.destroy()
    def lbl(self,p,t,size=11,bold=False,color=None,bg=None,**kw):
        c=self.colors(); return tk.Label(p,text=t,font=('Arial',size,'bold' if bold else 'normal'),fg=color or c['text'],bg=bg or c['bg'],**kw)
    def btn(self,p,t,cmd,color=None,fg='white'):
        return tk.Button(p,text=t,command=cmd,bg=color or self.PURPLE,fg=fg,activebackground=color or self.PURPLE,activeforeground=fg,relief='flat',bd=0,cursor='hand2',font=('Arial',10,'bold'),padx=13,pady=9)
    def card(self,p,pad=17):
        c=self.colors(); return tk.Frame(p,bg=c['card'],padx=pad,pady=pad,highlightbackground='#e5e8f0',highlightthickness=1)
    def login(self):
        self.clear(); c=self.colors(); self.r.configure(bg=c['bg']); box=tk.Frame(self.r,bg=c['bg']); box.place(relx=.5,rely=.5,anchor='center')
        self.lbl(box,'✦  CodeInclusive',29,True,self.PURPLE,c['bg']).pack(); self.lbl(box,'Программирование доступно каждому',12,color=c['muted'],bg=c['bg']).pack(pady=(5,22))
        f=self.card(box,30); f.pack(); self.lbl(f,'С возвращением!',21,True,bg=c['card']).pack(anchor='w'); self.lbl(f,'Войдите, чтобы продолжить обучение',10,color=c['muted'],bg=c['card']).pack(anchor='w',pady=(4,18))
        self.lbl(f,'Логин',10,True,bg=c['card']).pack(anchor='w'); u=tk.Entry(f,width=36,font=('Arial',12),relief='flat'); u.pack(ipady=9,pady=(5,13))
        self.lbl(f,'Пароль',10,True,bg=c['card']).pack(anchor='w'); p=tk.Entry(f,width=36,show='●',font=('Arial',12),relief='flat'); p.pack(ipady=9,pady=(5,17))
        def go():
            with db() as x: row=x.execute('SELECT id,username,role FROM users WHERE username=? AND password=?',(u.get().strip(),ph(p.get()))).fetchone()
            if row: self.user={'id':row[0],'name':row[1],'role':row[2]}; self.main()
            else: messagebox.showerror('Ошибка','Проверьте логин и пароль.')
        self.btn(f,'Войти в аккаунт  →',go).pack(fill='x'); tk.Button(f,text='Создать новый аккаунт',command=self.register,bg=c['card'],fg=self.PURPLE,relief='flat').pack(pady=(12,0))
        self.lbl(box,'Демо-администратор: admin / admin123',9,color=c['muted'],bg=c['bg']).pack(pady=18); p.bind('<Return>',lambda e:go())
    def register(self):
        self.clear(); c=self.colors(); f=self.card(self.r,30); f.place(relx=.5,rely=.5,anchor='center'); self.lbl(f,'Создать аккаунт',22,True,bg=c['card']).pack(anchor='w',pady=(0,18)); es=[]
        for name,secret in [('Имя пользователя',False),('Пароль',True),('Повторите пароль',True)]:
            self.lbl(f,name,10,True,bg=c['card']).pack(anchor='w'); e=tk.Entry(f,width=37,show='●' if secret else '',font=('Arial',11)); e.pack(ipady=8,pady=(5,12)); es.append(e)
        def save():
            name,pw,pw2=[e.get().strip() for e in es]
            if not name or len(pw)<4 or pw!=pw2: messagebox.showwarning('Проверка','Заполните поля. Пароли должны совпадать и содержать минимум 4 символа.'); return
            try:
                with db() as x: x.execute('INSERT INTO users(username,password,role,created) VALUES(?,?,?,?)',(name,ph(pw),'student',datetime.now().isoformat(timespec='minutes')))
                messagebox.showinfo('Готово','Аккаунт создан.'); self.login()
            except sqlite3.IntegrityError: messagebox.showerror('Ошибка','Такой логин уже занят.')
        self.btn(f,'Зарегистрироваться',save).pack(fill='x'); tk.Button(f,text='Назад',command=self.login,bg=c['card'],fg=self.PURPLE,relief='flat').pack(pady=10)
    def main(self,page='home'):
        self.clear(); c=self.colors(); self.r.configure(bg=c['bg']); shell=tk.Frame(self.r,bg=c['bg']); shell.pack(fill='both',expand=True)
        side=tk.Frame(shell,bg=self.DARK,width=220); side.pack(side='left',fill='y'); side.pack_propagate(False)
        tk.Label(side,text='✦  CodeInclusive',bg=self.DARK,fg='white',font=('Arial',17,'bold')).pack(anchor='w',padx=17,pady=(25,4)); tk.Label(side,text='ТВОЁ ПРОСТРАНСТВО РОСТА',bg=self.DARK,fg='#aaaed0',font=('Arial',8,'bold')).pack(anchor='w',padx=19,pady=(0,25))
        for icon,title,key in [('⌂','Главная','home'),('▤','Мои курсы','courses'),('✓','Мой прогресс','progress'),('☆','Избранное','saved'),('⚙','Доступность','access')]:
            tk.Button(side,text=f'  {icon}   {title}',anchor='w',command=lambda k=key:self.main(k),bg='#39345f' if page==key else self.DARK,fg='white' if page==key else '#d1d5e8',activebackground='#39345f',relief='flat',bd=0,padx=15,pady=12,font=('Arial',10),cursor='hand2').pack(fill='x',padx=10,pady=2)
        if self.user['role']=='admin': tk.Button(side,text='  ⚒   Администрирование',anchor='w',command=lambda:self.main('admin'),bg=self.DARK,fg='#d1d5e8',relief='flat',padx=15,pady=12).pack(fill='x',padx=10)
        tk.Frame(side,bg=self.DARK).pack(fill='both',expand=True); tk.Label(side,text='●  '+self.user['name'],bg=self.DARK,fg='white').pack(anchor='w',padx=18); tk.Button(side,text='Выйти из аккаунта',command=self.login,bg=self.DARK,fg='#b8bdd2',relief='flat').pack(anchor='w',padx=14,pady=15)
        main=tk.Frame(shell,bg=c['bg']); main.pack(side='left',fill='both',expand=True); top=tk.Frame(main,bg=c['card'],height=58,padx=25); top.pack(fill='x'); top.pack_propagate(False); self.lbl(top,'Платформа обучения  /  Учись в своём темпе',10,color=c['muted'],bg=c['card']).pack(side='left',pady=19); self.lbl(top,'Доступное обучение • Без спешки',9,True,self.GREEN,c['card']).pack(side='right',pady=19)
        self.body=tk.Frame(main,bg=c['bg'],padx=28,pady=23); self.body.pack(fill='both',expand=True)
        {'home':self.home,'courses':self.courses,'progress':self.progress,'saved':self.saved,'access':self.access,'admin':self.admin}.get(page,self.home)()
    def title(self,a,b): self.lbl(self.body,a,24,True).pack(anchor='w'); self.lbl(self.body,b,10,color=self.colors()['muted']).pack(anchor='w',pady=(5,18))
    def lessons(self,course=None):
        with db() as x: return x.execute('SELECT id,course,title,theory,example,question,answer FROM lessons'+(' WHERE course=?' if course else '')+' ORDER BY id',(course,) if course else ()).fetchall()
    def done(self,lid):
        with db() as x: z=x.execute('SELECT completed FROM progress WHERE user_id=? AND lesson_id=?',(self.user['id'],lid)).fetchone()
        return bool(z and z[0])
    def stats(self):
        with db() as x: total=x.execute('SELECT COUNT(*) FROM lessons').fetchone()[0]; done=x.execute('SELECT COUNT(*) FROM progress WHERE user_id=? AND completed=1',(self.user['id'],)).fetchone()[0]; score=x.execute('SELECT COALESCE(SUM(score),0) FROM progress WHERE user_id=?',(self.user['id'],)).fetchone()[0]
        return total,done,score
    def home(self):
        c=self.colors(); total,done,score=self.stats(); self.title('Привет, '+self.user['name']+'! 👋','Рады видеть тебя. Сегодня — отличный день, чтобы узнать что-то новое.')
        b=tk.Frame(self.body,bg='#39345f',padx=25,pady=22); b.pack(fill='x',pady=(0,18)); tk.Label(b,text='ТВОЙ ПУТЬ В IT НАЧИНАЕТСЯ ЗДЕСЬ',bg='#39345f',fg='#c9c4ff',font=('Arial',9,'bold')).pack(anchor='w'); tk.Label(b,text='Учись. Практикуйся. Создавай.',bg='#39345f',fg='white',font=('Arial',22,'bold')).pack(anchor='w',pady=8); tk.Label(b,text='Небольшие шаги каждый день приводят к большим результатам.',bg='#39345f',fg='#e0def5').pack(anchor='w'); self.btn(b,'Продолжить обучение  →',lambda:self.main('courses'),'white',self.DARK).pack(anchor='w',pady=(15,0))
        row=tk.Frame(self.body,bg=c['bg']); row.pack(fill='x',pady=(0,18))
        for a,v,h in [('Уроки пройдены',f'{done}/{total}','Твой учебный прогресс'),('Баллы',str(score),'За выполненные задания'),('Направления','4','Доступно для изучения')]:
            q=self.card(row); q.pack(side='left',fill='both',expand=True,padx=(0,10)); self.lbl(q,a,10,color=c['muted'],bg=c['card']).pack(anchor='w'); self.lbl(q,v,24,True,self.PURPLE,c['card']).pack(anchor='w',pady=5); self.lbl(q,h,9,color=c['muted'],bg=c['card']).pack(anchor='w')
        self.lbl(self.body,'Выбери направление',16,True).pack(anchor='w',pady=(0,10)); grid=tk.Frame(self.body,bg=c['bg']); grid.pack(fill='x')
        for course,desc,col in [('Python','Логика и первые программы','#3776ab'),('HTML','Структура веб-страниц','#e76f00'),('CSS','Стили и оформление','#2878c8'),('JavaScript','Интерактивность сайтов','#a58a00')]:
            q=self.card(grid,13); q.pack(side='left',fill='both',expand=True,padx=(0,9)); self.lbl(q,course,15,True,col,c['card']).pack(anchor='w'); self.lbl(q,desc,9,color=c['muted'],bg=c['card'],wraplength=145,justify='left').pack(anchor='w',pady=8); self.btn(q,'Открыть',lambda x=course:self.open_course(x)).pack(anchor='w')
    def courses(self):
        c=self.colors(); self.title('Мои курсы','Выбирай тему и проходи уроки в удобном темпе.')
        for course in ['Python','HTML','CSS','JavaScript']:
            ls=self.lessons(course); n=sum(self.done(z[0]) for z in ls); q=self.card(self.body,13); q.pack(fill='x',pady=5); self.lbl(q,course,15,True,{'Python':'#3776ab','HTML':'#e76f00','CSS':'#2878c8','JavaScript':'#a58a00'}[course],c['card']).pack(side='left'); self.lbl(q,f'{n} из {len(ls)} уроков',10,color=c['muted'],bg=c['card']).pack(side='left',padx=18); self.btn(q,'Перейти к урокам',lambda x=course:self.open_course(x)).pack(side='right')
    def open_course(self,course):
        c=self.colors()
        for w in self.body.winfo_children(): w.destroy()
        self.title(course,'Выбери урок, прочитай материал и выполни задание.')
        for lesson in self.lessons(course):
            q=self.card(self.body,12); q.pack(fill='x',pady=4); self.lbl(q,('✓' if self.done(lesson[0]) else '○')+'   '+lesson[2],11,True,self.GREEN if self.done(lesson[0]) else c['text'],c['card']).pack(side='left'); self.btn(q,'Открыть урок',lambda z=lesson:self.open_lesson(z),'#e9e7ff',self.PURPLE).pack(side='right')
    def open_lesson(self,z):
        lid,course,title,theory,example,question,answer=z; c=self.colors()
        for w in self.body.winfo_children(): w.destroy()
        self.title(title,course+'  /  Учебный материал'); q=self.card(self.body,21); q.pack(fill='both',expand=True)
        self.lbl(q,'ТЕОРИЯ',9,True,self.PURPLE,c['card']).pack(anchor='w'); t=tk.Text(q,height=5,wrap='word',font=('Arial',self.font),bg=c['bg'],fg=c['text'],relief='flat',padx=12,pady=10); t.pack(fill='x',pady=8); t.insert('1.0',theory); t.config(state='disabled')
        self.lbl(q,'ПРИМЕР КОДА',9,True,self.PURPLE,c['card']).pack(anchor='w'); code=tk.Text(q,height=5,wrap='none',font=('Consolas',self.font),bg='#171b2d',fg='#b9f6d2',relief='flat',padx=12,pady=10); code.pack(fill='x',pady=8); code.insert('1.0',example); code.config(state='disabled')
        self.lbl(q,'ПРОВЕРЬ СЕБЯ',10,True,bg=c['card']).pack(anchor='w',pady=(8,4)); self.lbl(q,question,11,bg=c['card']).pack(anchor='w'); e=tk.Entry(q,font=('Arial',self.font),relief='flat',bg=c['bg'],fg=c['text']); e.pack(fill='x',ipady=8,pady=8)
        def check():
            val=e.get().strip().lower().replace('()',''); expected=answer.lower().replace('()','')
            if not val: messagebox.showwarning('Ответ','Введи ответ.'); return
            if val==expected:
                with db() as x: x.execute('INSERT INTO progress(user_id,lesson_id,completed,score,completed_at) VALUES(?,?,1,10,?) ON CONFLICT(user_id,lesson_id) DO UPDATE SET completed=1,score=MAX(score,10),completed_at=excluded.completed_at',(self.user['id'],lid,datetime.now().isoformat(timespec='minutes')))
                messagebox.showinfo('Отлично!','Правильный ответ! Начислено 10 баллов.'); self.open_course(course)
            else: messagebox.showwarning('Попробуй ещё','Ответ неверный. Перечитай теорию и попробуй снова.')
        row=tk.Frame(q,bg=c['card']); row.pack(fill='x',pady=8); self.btn(row,'Проверить ответ',check).pack(side='left'); self.btn(row,'☆ В избранное',lambda:self.bookmark(lid),'#e9e7ff',self.PURPLE).pack(side='left',padx=8); self.btn(row,'← Назад',lambda:self.open_course(course),'#e9edf5',self.DARK).pack(side='right'); e.bind('<Return>',lambda ev:check())
    def bookmark(self,lid):
        with db() as x:
            if x.execute('SELECT 1 FROM bookmarks WHERE user_id=? AND lesson_id=?',(self.user['id'],lid)).fetchone(): x.execute('DELETE FROM bookmarks WHERE user_id=? AND lesson_id=?',(self.user['id'],lid)); msg='Урок удалён из избранного.'
            else: x.execute('INSERT INTO bookmarks(user_id,lesson_id) VALUES(?,?)',(self.user['id'],lid)); msg='Урок добавлен в избранное.'
        messagebox.showinfo('Избранное',msg)
    def progress(self):
        c=self.colors(); total,done,score=self.stats(); pct=int(done/total*100) if total else 0; self.title('Мой прогресс','Отслеживай результаты и радуйся каждому достижению.'); q=self.card(self.body,22); q.pack(fill='x'); self.lbl(q,'Общий прогресс обучения',14,True,bg=c['card']).pack(anchor='w'); self.lbl(q,f'{pct}% завершено  •  {done} из {total} уроков',12,True,self.PURPLE,c['card']).pack(anchor='w',pady=10); ttk.Progressbar(q,maximum=100,value=pct).pack(fill='x'); self.lbl(self.body,f'Всего заработано баллов: {score}',14,True).pack(anchor='w',pady=15)
        for course in ['Python','HTML','CSS','JavaScript']:
            ls=self.lessons(course); n=sum(self.done(z[0]) for z in ls); self.lbl(self.body,f'{course}: {n}/{len(ls)} уроков',10,True).pack(anchor='w',pady=(7,2)); ttk.Progressbar(self.body,maximum=max(1,len(ls)),value=n).pack(fill='x')
    def saved(self):
        c=self.colors(); self.title('Избранные уроки','Материалы, к которым можно вернуться в любое время.')
        with db() as x: rows=x.execute('SELECT l.id,l.course,l.title,l.theory,l.example,l.question,l.answer FROM lessons l JOIN bookmarks b ON b.lesson_id=l.id WHERE b.user_id=?',(self.user['id'],)).fetchall()
        if not rows: self.lbl(self.body,'Здесь пока пусто. Добавляй уроки в избранное во время обучения.',11,color=c['muted']).pack(anchor='w')
        for z in rows:
            q=self.card(self.body,12); q.pack(fill='x',pady=4); self.lbl(q,z[1]+'  •  '+z[2],11,True,bg=c['card']).pack(side='left'); self.btn(q,'Открыть',lambda a=z:self.open_lesson(a)).pack(side='right')
    def access(self):
        c=self.colors(); self.title('Настройки доступности','Настрой интерфейс под себя. Изменения применяются сразу.')
        q=self.card(self.body,22); q.pack(fill='x',pady=6); self.lbl(q,'Размер текста',14,True,bg=c['card']).pack(anchor='w'); self.lbl(q,'Увеличивай шрифт, если так удобнее читать уроки.',10,color=c['muted'],bg=c['card']).pack(anchor='w',pady=6); row=tk.Frame(q,bg=c['card']); row.pack(anchor='w'); self.btn(row,'A−',lambda:self.font_change(-1),'#e9e7ff',self.PURPLE).pack(side='left',padx=(0,7)); self.btn(row,'A+',lambda:self.font_change(1),'#e9e7ff',self.PURPLE).pack(side='left'); self.lbl(row,f'Текущий размер: {self.font}',10,color=c['muted'],bg=c['card']).pack(side='left',padx=12)
        q2=self.card(self.body,22); q2.pack(fill='x',pady=6); self.lbl(q2,'Цветовая тема',14,True,bg=c['card']).pack(anchor='w'); self.btn(q2,'Переключить светлую / тёмную тему',self.theme,'#e9e7ff',self.PURPLE).pack(anchor='w',pady=8)
        q3=self.card(self.body,22); q3.pack(fill='x',pady=6); self.lbl(q3,'Полезные возможности',14,True,bg=c['card']).pack(anchor='w')
        for tip in ['• Клавиша Enter отправляет ответ в задании.','• Уроки можно проходить в собственном темпе.','• Увеличение шрифта помогает комфортнее читать.','• Основные разделы доступны через меню слева.']: self.lbl(q3,tip,10,color=c['muted'],bg=c['card']).pack(anchor='w',pady=3)
    def font_change(self,d): self.font=max(9,min(20,self.font+d)); self.main('access')
    def theme(self): self.dark=not self.dark; self.main('access')
    def admin(self):
        c=self.colors(); self.title('Администрирование','Просмотр пользователей и добавление учебных материалов.'); tabs=ttk.Notebook(self.body); ut=tk.Frame(tabs,bg=c['bg'],padx=10,pady=10); lt=tk.Frame(tabs,bg=c['bg'],padx=10,pady=10); tabs.add(ut,text='Пользователи'); tabs.add(lt,text='Уроки'); tabs.pack(fill='both',expand=True)
        tree=ttk.Treeview(ut,columns=('id','name','role','date'),show='headings');
        for k,v,w in [('id','№',50),('name','Логин',200),('role','Роль',120),('date','Дата регистрации',220)]: tree.heading(k,text=v); tree.column(k,width=w)
        tree.pack(fill='both',expand=True)
        with db() as x:
            for z in x.execute('SELECT id,username,role,created FROM users'): tree.insert('','end',values=z)
        lt_tree=ttk.Treeview(lt,columns=('id','course','title'),show='headings')
        for k,v,w in [('id','№',50),('course','Курс',150),('title','Название урока',350)]: lt_tree.heading(k,text=v); lt_tree.column(k,width=w)
        lt_tree.pack(fill='both',expand=True)
        with db() as x:
            for z in x.execute('SELECT id,course,title FROM lessons'): lt_tree.insert('','end',values=z)
        self.btn(lt,'Добавить урок',self.add_lesson).pack(anchor='e',pady=10)
    def add_lesson(self):
        w=tk.Toplevel(self.r); w.title('Добавить урок'); w.geometry('560x650'); w.grab_set(); c=self.colors(); f=tk.Frame(w,bg=c['bg'],padx=20,pady=16); f.pack(fill='both',expand=True); self.lbl(f,'Новый учебный материал',18,True).pack(anchor='w'); course=tk.StringVar(value='Python'); ttk.Combobox(f,textvariable=course,values=['Python','HTML','CSS','JavaScript'],state='readonly').pack(fill='x',pady=8); fields={}
        for title,key,height in [('Название','title',1),('Теория','theory',5),('Пример кода','example',4),('Вопрос','question',2),('Правильный ответ','answer',1)]: self.lbl(f,title,10,True).pack(anchor='w'); e=tk.Text(f,height=height,font=('Arial',10),wrap='word'); e.pack(fill='x',pady=4); fields[key]=e
        def save():
            vals={k:e.get('1.0','end').strip() for k,e in fields.items()}
            if not all(vals.values()): messagebox.showwarning('Проверка','Заполни все поля.'); return
            with db() as x: x.execute('INSERT INTO lessons(course,title,theory,example,question,answer) VALUES(?,?,?,?,?,?)',(course.get(),vals['title'],vals['theory'],vals['example'],vals['question'],vals['answer']))
            messagebox.showinfo('Готово','Урок добавлен.'); w.destroy(); self.main('admin')
        self.btn(f,'Сохранить урок',save).pack(fill='x',pady=8)

if __name__=='__main__':
    init_db(); root=tk.Tk(); App(root); root.mainloop()
