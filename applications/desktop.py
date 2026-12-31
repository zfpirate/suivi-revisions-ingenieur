import json, tkinter as tk, os, sys
from tkinter import ttk, filedialog, messagebox, simpledialog
from pathlib import Path
from datetime import datetime
base=Path(getattr(sys,'_MEIPASS',Path(__file__).parent))
folder=Path(os.environ.get('LOCALAPPDATA',str(Path.home())))/'CapULiege'
folder.mkdir(parents=True,exist_ok=True)
savefile=folder/'carnet.json'
def read(p): return json.loads(p.read_text(encoding='utf-8'))
subjects=read(base/'subjects.json')
try: data=read(savefile)
except Exception: data=read(base/'initial.json')
def persist():
    tmp=savefile.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
    tmp.replace(savefile)
root=tk.Tk();root.title('Suivi Révisions Ingénieur');root.geometry('940x690');root.minsize(700,480)
style=ttk.Style();style.theme_use('clam')
style.configure('TButton',padding=7)
style.configure('Title.TLabel',font=('Segoe UI',23,'bold'),foreground='#176855')
header=ttk.Frame(root,padding=16);header.pack(fill='x')
ttk.Label(header,text='Suivi Révisions Ingénieur',style='Title.TLabel').pack(side='left')
progress=ttk.Label(header);progress.pack(side='right')
bar=ttk.Frame(root,padding=(16,0,16,10));bar.pack(fill='x')
names={'todo':'À faire','doing':'En cours','review':'À revoir','done':'Terminé'}
ids={s['name']:s['id'] for s in subjects}
choice=tk.StringVar(value='Toutes les matières'); filt=tk.StringVar(value='Tous les statuts')
ttk.Combobox(bar,textvariable=choice,values=['Toutes les matières']+list(ids),state='readonly',width=32).pack(side='left',padx=3)
ttk.Combobox(bar,textvariable=filt,values=['Tous les statuts']+list(names.values()),state='readonly',width=18).pack(side='left',padx=3)
frame=ttk.Frame(root,padding=(16,0));frame.pack(fill='both',expand=True)
tree=ttk.Treeview(frame,columns=('subject','status'),show='tree headings',selectmode='browse')
tree.heading('#0',text='Chapitre');tree.heading('subject',text='Matière');tree.heading('status',text='Statut')
tree.column('#0',width=420);tree.column('subject',width=185);tree.column('status',width=100)
scroll=ttk.Scrollbar(frame,orient='vertical',command=tree.yview);tree.configure(yscrollcommand=scroll.set)
tree.pack(side='left',fill='both',expand=True);scroll.pack(side='right',fill='y')
def refresh(*_):
    tree.delete(*tree.get_children())
    for t in data['tasks']:
        sn=next((s['name'] for s in subjects if s['id']==t['subject']),'')
        if choice.get()!='Toutes les matières' and sn!=choice.get():continue
        if filt.get()!='Tous les statuts' and names[t['status']]!=filt.get():continue
        tree.insert('','end',iid=t['id'],text=t['name'],values=(sn,names[t['status']]))
    done=sum(t['status']=='done' for t in data['tasks'])
    progress.configure(text=f"{done}/{len(data['tasks'])} terminés")
def selected():
    sel=tree.selection()
    return next((t for t in data['tasks'] if sel and t['id']==sel[0]),None)
def status(st):
    t=selected()
    if t:t['status']=st;persist();refresh()
def edit(*_):
    t=selected()
    if not t:return
    win=tk.Toplevel(root);win.title(t['name']);win.geometry('480x300')
    ttk.Label(win,text=t['name'],wraplength=440,padding=12).pack(fill='x')
    txt=tk.Text(win,height=8,wrap='word');txt.pack(fill='both',expand=True,padx=12);txt.insert('1.0',t['note'])
    def save():t['note']=txt.get('1.0','end-1c');persist();win.destroy()
    ttk.Button(win,text='Enregistrer les notes',command=save).pack(pady=10)
tree.bind('<Double-1>',edit);choice.trace_add('write',refresh);filt.trace_add('write',refresh)
def synthesis():
    t=selected()
    if not t:return
    win=tk.Toplevel(root);win.title('Synthèse — '+t['name']);win.geometry('560x380')
    ttk.Label(win,text=t['name'],wraplength=510,padding=12).pack(fill='x')
    txt=tk.Text(win,wrap='word');txt.pack(fill='both',expand=True,padx=12)
    txt.insert('1.0',t.get('synthesis',''))
    def save():
        t['synthesis']=txt.get('1.0','end-1c');persist();win.destroy()
    ttk.Button(win,text='Enregistrer la synthèse',command=save).pack(pady=10)
actions=ttk.Frame(root,padding=12);actions.pack(fill='x')
for st,label in names.items():ttk.Button(actions,text=label,command=lambda s=st:status(s)).pack(side='left',padx=2)
ttk.Button(actions,text='Notes',command=edit).pack(side='left',padx=3)
ttk.Button(actions,text='Synthèse',command=synthesis).pack(side='left',padx=3)
def add():
    name=simpledialog.askstring('Nouveau chapitre','Nom du chapitre',parent=root)
    if not name:return
    win=tk.Toplevel(root);win.title('Matière');v=tk.StringVar(value=subjects[0]['name'])
    ttk.Combobox(win,textvariable=v,values=list(ids),state='readonly').pack(padx=15,pady=12)
    def ok():
        data['tasks'].append(dict(id=str(datetime.now().timestamp()),subject=ids[v.get()],name=name,status='todo',note='',custom=True))
        persist();win.destroy();choice.set('Toutes les matières');filt.set('Tous les statuts');refresh()
    ttk.Button(win,text='Ajouter',command=ok).pack(pady=8)
ttk.Button(actions,text='+ Chapitre',command=add).pack(side='left',padx=3)
def export():
    p=filedialog.asksaveasfilename(defaultextension='.json',filetypes=[('Carnet JSON','*.json')])
    if p:Path(p).write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
def load():
    global data
    p=filedialog.askopenfilename(filetypes=[('Carnet JSON','*.json')])
    if not p:return
    try:
        d=read(Path(p)); assert d['version']==1 and isinstance(d['tasks'],list) and isinstance(d['journal'],list)
        assert all(t['status'] in names and t['subject'] in ids.values() and isinstance(t['name'],str) and isinstance(t['id'],str) for t in d['tasks'])
        if messagebox.askyesno('Importer','Remplacer le carnet actuel ?'):
            data=d;persist();refresh()
    except Exception:messagebox.showerror('Erreur','Carnet invalide.')
def journal():
    win=tk.Toplevel(root);win.title('Journal');win.geometry('470x330')
    box=tk.Text(win,wrap='word');box.pack(fill='both',expand=True,padx=12,pady=12)
    def show():
        box.delete('1.0','end')
        for j in reversed(data['journal']):box.insert('end',f"{j['date']} · {j['minutes']} min · {j['title']}\n{j['note']}\n\n")
    def new():
        title=simpledialog.askstring('Séance','Sujet',parent=win)
        if not title:return
        mins=simpledialog.askinteger('Séance','Durée en minutes',minvalue=1,maxvalue=1440,parent=win)
        if not mins:return
        note=simpledialog.askstring('Séance','Notes',parent=win) or ''
        data['journal'].append(dict(id=str(datetime.now().timestamp()),date=datetime.now().date().isoformat(),title=title,minutes=mins,note=note))
        persist();show()
    ttk.Button(win,text='+ Séance',command=new).pack(pady=8);show()
foot=ttk.Frame(root,padding=(12,0,12,12));foot.pack(fill='x')
import webbrowser
for text,fn in [('Journal',journal),('Exporter',export),('Importer',load),('Dernière version',lambda:webbrowser.open('https://github.com/zfpirate/suivi-revisions-ingenieur/releases/latest'))]:ttk.Button(foot,text=text,command=fn).pack(side='left',padx=3)
refresh();root.mainloop()
