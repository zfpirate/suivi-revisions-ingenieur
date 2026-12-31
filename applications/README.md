# Suivi Révisions Ingénieur — Applications

Deux applications de révision hors ligne avec 104 chapitres, notes, statuts et journal.

- Windows utilise une interface WebView bleue et enregistre automatiquement dans le dossier utilisateur de Windows.
- Android utilise une activité Java et une interface WebView embarquée. Le carnet est conservé dans les données locales de l’application.
- Les fichiers JSON exportés sont interchangeables entre les deux applications. La synchronisation automatique entre appareils n’est pas incluse.
- Chaque chapitre possède une synthèse modifiable séparément des notes.
- Le bouton de mise à jour ouvre la dernière release GitHub. L’installation reste manuelle.
- Le tableau de bord bleu adapte sa disposition aux écrans mobiles et aux fenêtres larges. Les compteurs et l’anneau affichent la progression.
- La rubrique Mes synthèses classe les fiches par matière et chapitre. Chaque fiche accepte du texte et jusqu’à six images compressées, avec une limite totale de stockage pour le carnet.

## Windows

Avec Python et WebView2 Runtime installés, depuis ce dossier sous Windows :

```powershell
python -m pip install pywebview pyinstaller
python -m PyInstaller --onefile --windowed --name SuiviRevisionsIngenieur --collect-all webview --collect-all pythonnet --collect-all clr_loader --add-data "dashboard.html;." --add-data "initial.json;." --add-data "subjects.json;." desktop.py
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
