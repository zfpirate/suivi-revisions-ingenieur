from pathlib import Path
p=Path(__file__).parent
a=p/'android/app/src/main/assets'
s=(p/'dashboard.html').read_text(encoding='utf-8')
s=s.replace('<script>','<script>window.isAndroid=true;</script><script>',1)
s=s.replace('__SUBJECTS__',(p/'subjects.json').read_text(encoding='utf-8')).replace('__INITIAL__',(p/'initial.json').read_text(encoding='utf-8'))
(a/'index.html').write_text(s,encoding='utf-8')
