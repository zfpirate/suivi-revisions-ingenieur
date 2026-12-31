import json, os, sys, webbrowser
from pathlib import Path
import webview

BASE=Path(getattr(sys,'_MEIPASS',Path(__file__).parent))
FOLDER=Path(os.environ.get('LOCALAPPDATA',str(Path.home())))/'CapULiege'
FOLDER.mkdir(parents=True,exist_ok=True)
SAVE=FOLDER/'carnet.json'
URL='https://github.com/zfpirate/suivi-revisions-ingenieur/releases/latest'
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
class Api:
    def load(self):
        try:return read(SAVE)
        except Exception:return read(BASE/'initial.json')
    def save(self,data):
        tmp=SAVE.with_suffix('.tmp')
        tmp.write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')
        tmp.replace(SAVE)
        return True
    def export_file(self,data):
        p=window.create_file_dialog(webview.FileDialog.SAVE,save_filename='suivi-revisions-carnet.json',file_types=('Carnet JSON (*.json)',))
        if p:
            path=p if isinstance(p,str) else p[0]
            Path(path).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    def import_file(self):
        p=window.create_file_dialog(webview.FileDialog.OPEN,allow_multiple=False,file_types=('Carnet JSON (*.json)',))
        if not p:return None
        try:return read(p if isinstance(p,str) else p[0])
        except Exception:return None
    def update(self):webbrowser.open(URL)

html=(BASE/'dashboard.html').read_text(encoding='utf-8')
html=html.replace('__SUBJECTS__',(BASE/'subjects.json').read_text(encoding='utf-8'))
html=html.replace('__INITIAL__',(BASE/'initial.json').read_text(encoding='utf-8'))
window=webview.create_window('Suivi Révisions Ingénieur',html=html,js_api=Api(),width=1280,height=720,min_size=(620,450),background_color='#edf3fb')
webview.start()
