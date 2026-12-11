# CodeAlpha_LanguageTranslator

Language translation tool built for the **CodeAlpha AI Internship (Task 1)**.

## Features
- Enter text, choose source and target languages (21 languages incl. Telugu, Hindi, Tamil)
- Auto-detect source language
- Translation through a free translation API (MyMemory), no API key needed
- Translated text shown clearly next to the input
- Copy button, swap languages button, and text-to-speech (Listen / Stop)
- Command-line version in `main.py` using Google Translate (`deep-translator`) and gTTS

## Run the web app
Open `index.html` in a browser (Chrome or Edge recommended). An internet connection is needed.

## Run the command-line version
```bash
pip install -r requirements.txt
python main.py "Hello, how are you?" --source en --target te --speak
```

## Notes
- The web version accepts up to 500 characters per translation (API limit).
- Listen uses your browser's installed voices, so some languages may have no voice on your device.

## Tech
HTML, CSS, JavaScript, Python, MyMemory API, Web Speech API, deep-translator, gTTS

## Screenshot
<img width="1907" height="873" alt="image" src="https://github.com/user-attachments/assets/02050190-a9c3-4612-97e7-c602d678be57" />

