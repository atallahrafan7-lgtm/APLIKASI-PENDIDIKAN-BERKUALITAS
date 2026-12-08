import json
from pathlib import Path

from assessment import school_assessment
from quiz import run_quiz


BASE_DIR = Path(__file__).resolve().parent


def load_program_data():
    data_file = BASE_DIR / "program_data.json"
    with data_file.open("r", encoding="utf-8") as file:
        return json.load(file)


DATA = load_program_data()


def print_header(title):
    print("\n" + "=" * 48)
    print(title.center(48))
    print("=" * 48)


def show_sdg4():
    print_header("TUJUAN SDGs 4")
    print(DATA["title"])
    print(f"\n{DATA['description']}")
    print("\nContoh penerapannya:")
    for example in DATA["examples"]:
        print(f"- {example}")


def main():
    while True:
        print_header("PROJEK PENDIDIKAN BERKUALITAS")
        print("1. Tujuan dan contoh SDGs 4")
        print("2. Ikuti kuis pengetahuan")
        print("3. Nilai kesiapan sekolah")
        print("4. Keluar")

        choice = input("\nPilih menu (1-4): ").strip()

        if choice == "1":
            show_sdg4()
        elif choice == "2":
            run_quiz()
        elif choice == "3":
            school_assessment()
        elif choice == "4":
            print("\nTerima kasih. Mari bersama mendukung pendidikan berkualitas!")
            break
        else:
            print("\nMenu tidak valid. Silakan pilih 1 sampai 4.")

        input("\nTekan ENTER untuk kembali ke menu...")


if __name__ == "__main__":
    main()