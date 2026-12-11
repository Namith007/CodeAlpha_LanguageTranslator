import argparse

from deep_translator import GoogleTranslator
from gtts import gTTS


def main():
    parser = argparse.ArgumentParser(description="Translate text between languages.")
    parser.add_argument("text", help="Text to translate")
    parser.add_argument("--source", default="auto", help="Source language code (default: auto-detect)")
    parser.add_argument("--target", default="hi", help="Target language code, e.g. hi, te, fr")
    parser.add_argument("--speak", action="store_true", help="Save the translation as translation.mp3")
    args = parser.parse_args()

    translated = GoogleTranslator(source=args.source, target=args.target).translate(args.text)
    print(translated)

    if args.speak:
        gTTS(text=translated, lang=args.target.split("-")[0]).save("translation.mp3")
        print("Audio saved to translation.mp3")


if __name__ == "__main__":
    main()
