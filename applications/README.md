# Suivi Révisions Ingénieur — Applications

Deux applications de révision hors ligne avec 104 chapitres, notes, statuts et journal.

- Windows utilise Tkinter et enregistre automatiquement dans le dossier utilisateur de Windows.
- Android utilise une activité Java et une interface WebView embarquée. Le carnet est conservé dans les données locales de l’application.
- Les fichiers JSON exportés sont interchangeables entre les deux applications. La synchronisation automatique entre appareils n’est pas incluse.
- Chaque chapitre possède une synthèse modifiable séparément des notes.
- Le bouton de mise à jour ouvre la dernière release GitHub. L’installation reste manuelle.

## Windows

Avec Python et PyInstaller installés, depuis ce dossier sous Windows :

```powershell
python -m pip install pyinstaller
python -m PyInstaller --onefile --windowed --name SuiviRevisionsIngenieur --add-data "initial.json;." --add-data "subjects.json;." desktop.py
```

Le programme se trouve dans `dist/SuiviRevisionsIngenieur.exe`.

## Android

Installer un JDK 21, le SDK Android 36 et Gradle 8.13. Depuis ce dossier :

```sh
python build_mobile.py
gradle -p android assembleDebug
```

Le fichier se trouve dans `android/app/build/outputs/apk/debug/app-debug.apk`. La version publiée est une compilation de débogage installable pour essais.

## Fichiers

`desktop.py` contient l’application Windows. `android/` contient le projet Android. `initial.json` et `subjects.json` définissent le programme de départ. `mobile-template.html` et `build_mobile.py` génèrent l’interface Android embarquée.
