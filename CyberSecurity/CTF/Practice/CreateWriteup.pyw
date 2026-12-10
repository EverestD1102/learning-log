from pathlib import Path
from datetime import date
import re
import tkinter as tk
from tkinter import ttk, messagebox

BASE = Path(__file__).resolve().parent
SITES = ['PicoCTF', 'AlpacaHack']
GENRES = ['Generalskill', 'Web', 'Forensic', 'Crypto', 'Pwn', 'Reversing', 'Misc-Osint']

def duration(value):
    if not re.fullmatch(r'[0-9]+', value.strip()):
        raise ValueError('解答時間は0以上の整数（分）で入力してください。')
    m = int(value)
    h, r = divmod(m, 60)
    return f'{m}min' if not h else f'{h}h' + (f'{r}m' if r else '')

def filename(name, site):
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]', '_', name.strip()).rstrip('. ').replace(' ', '-')
    if not s:
        raise ValueError('問題名を入力してください。')
    if re.fullmatch(r'(?i:CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])', s.split('.')[0]):
        s = '_' + s
    return f'{s}({site}).md'

def render(template, name, site, genre, difficulty, minutes, status):
    content, count = re.subn(r'^# 問題名[ \t]*$', lambda _: '# ' + name, template, count=1, flags=re.M)
    if not count:
        raise ValueError('テンプレートに「# 問題名」がありません。')
    fields = {'解答日': date.today().isoformat(), 'サイト': site, 'ジャンル': genre,
              '体感難易度': f'{difficulty}/10', '解答時間': duration(minutes), 'Status': status}
    for key, value in fields.items():
        content, count = re.subn(r'^\|[ \t]*' + re.escape(key) + r'[ \t]*\|[^\n]*\|[ \t]*$', lambda _: f'| {key} | {value} |', content, count=1, flags=re.M)
        if not count:
            raise ValueError(f'テンプレートに「{key}」がありません。')
    return re.sub(r'^\|[ \t]*ポイント[ \t]*\|[^\n]*\|[ \t]*\n?', '', content, count=1, flags=re.M)

def main():
    root = tk.Tk()
    root.title('Writeup Generator')
    root.resizable(False, False)
    frame = ttk.Frame(root, padding=22)
    frame.grid(sticky='nsew')
    name = tk.StringVar(); site = tk.StringVar(value=SITES[0]); genre = tk.StringVar(value=GENRES[0])
    difficulty = tk.IntVar(value=1); minutes = tk.StringVar(); status = tk.StringVar(value='Solved')
    preview = tk.StringVar(); time_preview = tk.StringVar()
    row = 0
    def label(text):
        nonlocal row
        ttk.Label(frame, text=text).grid(row=row, column=0, sticky='w', pady=(10, 4)); row += 1
    def choices(title, var, items, cols):
        nonlocal row
        label(title)
        group = ttk.Frame(frame); group.grid(row=row, column=0, sticky='ew'); row += 1
        for i, item in enumerate(items):
            tk.Radiobutton(group, text=str(item), variable=var, value=item, indicatoron=False,
                           width=12 if cols <= 2 else 5, padx=5, pady=5, selectcolor='#b9d9fa').grid(row=i//cols, column=i%cols, padx=2, pady=2, sticky='ew')
        for c in range(cols): group.columnconfigure(c, weight=1)
    ttk.Label(frame, text='Writeup Generator', font=('Segoe UI', 18, 'bold')).grid(row=row, column=0, sticky='w'); row += 1
    label('問題名'); entry = ttk.Entry(frame, textvariable=name, width=48); entry.grid(row=row, column=0, sticky='ew'); row += 1
    label('解答日（自動取得）'); ttk.Label(frame, text=date.today().isoformat()).grid(row=row, column=0, sticky='w'); row += 1
    choices('サイト', site, SITES, 2)
    choices('ジャンル', genre, GENRES, 2)
    choices('体感難易度（1～10）', difficulty, list(range(1, 11)), 5)
    label('解答時間（分）'); ttk.Entry(frame, textvariable=minutes).grid(row=row, column=0, sticky='ew'); row += 1
    ttk.Label(frame, textvariable=time_preview).grid(row=row, column=0, sticky='w'); row += 1
    choices('Status', status, ['Solved', 'Unsolved'], 2)
    label('生成ファイル名'); ttk.Label(frame, textvariable=preview, wraplength=390).grid(row=row, column=0, sticky='w'); row += 1
    def update(*_):
        try: preview.set(filename(name.get(), site.get()))
        except ValueError: preview.set(f'問題名({site.get()}).md')
        try: time_preview.set('記録形式：' + duration(minutes.get()))
        except ValueError: time_preview.set('記録形式：未入力または無効')
    def create():
        try:
            n = name.get().strip()
            if not n: raise ValueError('問題名を入力してください。')
            output = BASE / filename(n, site.get())
            content = render((BASE / 'Template.md').read_text(encoding='utf-8-sig'), n, site.get(), genre.get(), difficulty.get(), minutes.get(), status.get())
            with output.open('x', encoding='utf-8', newline='\n') as f: f.write(content)
        except FileExistsError:
            messagebox.showerror('エラー', '同名ファイルが既に存在します。上書きはしません。', parent=root)
        except (OSError, ValueError) as e:
            messagebox.showerror('エラー', str(e), parent=root)
        else:
            messagebox.showinfo('作成完了', f'保存しました。\n{output}', parent=root)
    ttk.Button(frame, text='Writeupを作成', command=create).grid(row=row, column=0, sticky='ew', pady=(16, 0))
    name.trace_add('write', update); site.trace_add('write', update); minutes.trace_add('write', update); update(); entry.focus_set()
    root.mainloop()

if __name__ == '__main__':
    main()
