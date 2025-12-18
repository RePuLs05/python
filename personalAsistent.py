from datetime import datetime
def calculate_age():
    birth_date_str = input("შეიყვანეთ თქვენი დაბადების თარიღი (YYYY-MM-DD ფორმატში): ")
    try:
        birth_date = datetime.strptime(birth_date_str, "%Y-%m-%d")
        today = datetime.now()
        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
        print(f"თქვენი ასაკია: {age} წელი")
    except ValueError:
        print("არასწორი თარიღის ფორმატი. გთხოვთ, გამოიყენოთ YYYY-MM-DD ფორმატი.")

def text_analysis():
    text = input("შეიყვანეთ ტექსტი: ").strip()

    # სიტყვების რაოდენობა (მარტივი განრიგით, whitespace-ზე დაყრდნობით)
    words = [w for w in text.split() if w]
    word_count = len(words)

    # ასოების რაოდენობა (მცირე რეესტრში)
    letters = [ch.lower() for ch in text if ch.isalpha()]
    letter_count = len(letters)

    # პალინდრომის შემოწმება (მხოლოდ ალფანუმერიკული სიმბოლოები, case-insensitive)
    cleaned = ''.join(ch.lower() for ch in text if ch.isalnum())
    is_palindrome = bool(cleaned) and cleaned == cleaned[::-1]

    # ყველაზე ხშირად გამოყენებული ასო (პირადი ავლუვი)
    if letters:
        counts = {}
        for ch in letters:
            counts[ch] = counts.get(ch, 0) + 1
        max_count = max(counts.values())
        most_common_letter = sorted([k for k, v in counts.items() if v == max_count])[0]
        most_common_str = f"'{most_common_letter}' ({max_count} ჯერ)"
    else:
        most_common_str = "ასოები არ მოიძებნა"

    print(f"სიტყვების რაოდენობა: {word_count}")
    print(f"ასოების რაოდენობა: {letter_count}")
    print(f"პალინდრომია: {'კი' if is_palindrome else 'არა'}")
    print(f"ყველაზე ხშირად გამოყენებული ასო: {most_common_str}")
def number_statistics():
    numbers_str = input("შეიყვანეთ რიცხვები, განყოფილებით (მაგ. 1,2,3): ")
    try:
        numbers = [float(num.strip()) for num in numbers_str.split(',') if num.strip()]
        if not numbers:
            print("რიცხვები არ არის შეყვანილი.")
            return
        total = sum(numbers)
        average = total / len(numbers)
        minimum = min(numbers)
        maximum = max(numbers)
        print(f"ჯამი: {total}")
        print(f"საშუალო: {average}")
        print(f"მინიმუმი: {minimum}")
        print(f"მაქსიმუმი: {maximum}")
    except ValueError:
        print("გთხოვთ, შეიყვანოთ მხოლოდ რიცხვები, განყოფილებით.")
def student_dictionary():
    s = input("შეიყვანეთ სტუდენტები ფორმატში სახელი:ქული, (მაგ. Giorgi:85, Nino:92): ").strip()
    if not s:
        print("სტუდენტები არ არის შეყვანილი.")
        return

    entries = [e.strip() for e in s.split(',') if e.strip()]
    students = {}
    for e in entries:
        if ':' not in e:
            print(f"გაუმართავი ჩანაწერი წაიბრალეთ: '{e}'")
            continue
        name, score_str = e.split(':', 1)
        name = name.strip()
        try:
            score = float(score_str.strip())
        except ValueError:
            print(f"არასწორი ქულა ჩანაწერისთვის '{e}' — გამოტოვა.")
            continue
        students[name] = score

    if not students:
        print("უნდა იყოს at least ერთი სწორი ჩანაწერი.")
        return

    # 80 ზე მეტი ქულის მქონე სტუდენტები
    top_students = [name for name, sc in students.items() if sc > 80]
    print(f"80-ზე მეტი ქულა მქონე სტუდენტების რაოდენობა: {len(top_students)}")
    if top_students:
        print("სტუდენტების სახელები:", ", ".join(top_students))

    # საშუალო ქულა
    scores = list(students.values())
    average = sum(scores) / len(scores)
    print(f"საშუალო ქულა: {average:.2f}")

    # საუკეთესო სტუდენტი(ები)
    max_score = max(scores)
    best = [name for name, sc in students.items() if sc == max_score]
    if len(best) == 1:
        print(f"საუკეთესო სტუდენტი: {best[0]} ({max_score})")
    else:
        print(f"საუკეთესო სტუდენტები ({max_score} ქულით): {', '.join(best)}")

    # ქულების შებრუნება (value -> key) მხოლოდ უნიკალური ქულებისთვის
    counts = {}
    for sc in scores:
        counts[sc] = counts.get(sc, 0) + 1
    reversed_map = {sc: name for name, sc in students.items() if counts.get(sc, 0) == 1}
    if reversed_map:
        print("უნიკალური ქულების შებრუნება (ქულა -> სახელი):")
        for sc, name in sorted(reversed_map.items(), reverse=True):
            # თუ ქულა არის მთელი, აჩვენებთ როგორც იენტეგერი
            sc_display = int(sc) if sc.is_integer() else sc
            print(f"{sc_display} -> {name}")
    else:
        print("უნიკალური ქულები არ მოიძებნა.")
while True: 
    print("---Minimal Personal Assistant---")
    print("1. ასაკის გამოთვლა")
    print("2. ტექსტის ანალიზი")
    print("3. რიცხვების სტატისტიკა")
    print("4. სტუდენტების ლექსიკონი")
    print("5. გამოსვლა")
    choice = input("აირჩიეთ ოპცია (1-5): ")
    if choice == '5':
        break
    elif choice == '1':
        calculate_age()
    elif choice == '2':
        text_analysis()
    elif choice == '3':
        number_statistics()
    elif choice == '4':
        student_dictionary()
    else:
        print("არასწორი არჩევანი. გთხოვთ, სცადოთ თავიდან.")