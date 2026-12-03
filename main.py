```python
import json
import os

import matplotlib.pyplot as plt

DAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб"]
OVERLOAD_THRESHOLD = 6
GAP_THRESHOLD = 3
DATA_FILE = "schedule.json"
REPORT_FILE = "report.txt"

def input_schedule():
    schedule = []
    print("\n=== Ввод расписания ===")
    print("Формат: название предмета, день (1-6), часы. Пустая строка — закончить.\n")

    while True:
        name = input("Предмет (или Enter, чтобы закончить): ").strip()
        if not name:
            break

        try:
            day = int(input(f"  День (1-{len(DAYS)}): ")) - 1
            if not 0 <= day < len(DAYS):
                print("  ! День вне диапазона, пропускаю.")
                continue

            hours = int(input("  Часы: "))
            if hours < 1:
                print("  ! Часы должны быть больше 0, пропускаю.")
                continue
        except ValueError:
            print("  ! Нужно ввести число, пропускаю.")
            continue

        schedule.append({"name": name, "day": day, "hours": hours})
        print(f"  + Добавлено: {name}, {DAYS[day]}, {hours} ч\n")

    return schedule

def save_schedule(schedule):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(schedule, f, ensure_ascii=False, indent=2)
    print(f"\nДанные сохранены в {DATA_FILE}")

def load_schedule():
    if not os.path.exists(DATA_FILE):
        return None
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def calculate_by_day(schedule):
    totals = [0] * len(DAYS)
    for item in schedule:
        totals[item["day"]] += item["hours"]
    return totals

def find_gaps(totals):
    return [DAYS[i] for i, h in enumerate(totals) if 0 < h < GAP_THRESHOLD]

def find_overloads(totals):
    return [DAYS[i] for i, h in enumerate(totals) if h > OVERLOAD_THRESHOLD]

def plot_chart(totals):
    colors = ["#dc2626" if h > OVERLOAD_THRESHOLD else "#2563eb" for h in totals]

    plt.figure(figsize=(8, 4.5))
    bars = plt.bar(DAYS, totals, color=colors, width=0.6)

    for bar, val in zip(bars, totals):
        if val > 0:
            plt.text(bar.get_x() + bar.get_width() / 2, val + 0.1,
                     str(val), ha="center", va="bottom", fontsize=10)

    plt.axhline(OVERLOAD_THRESHOLD, color="#9ca3af", linestyle="--",
                linewidth=1, label=f"Порог перегруза ({OVERLOAD_THRESHOLD} ч)")

    plt.title("Учебная нагрузка по дням недели")
    plt.xlabel("День недели")
    plt.ylabel("Часы")
    plt.ylim(0, max(max(totals) + 2, OVERLOAD_THRESHOLD + 2))
    plt.legend()
    plt.tight_layout()
    plt.savefig("chart.png", dpi=120)
    print("График сохранён в chart.png")
    plt.show()

def build_report(schedule, totals):
    total = sum(totals)
    overloads = find_overloads(totals)
    gaps = find_gaps(totals)

    lines = []
    lines.append("ОТЧЁТ: АНАЛИЗ УЧЕБНОЙ НАГРУЗКИ")
    lines.append("=" * 40)
    lines.append(f"Всего часов в неделю: {total}")
    lines.append("")

    lines.append("Нагрузка по дням:")
    for i, h in enumerate(totals):
        if h == 0:
            continue
        status = "ПЕРЕГРУЗ" if h > OVERLOAD_THRESHOLD else "норма"
        lines.append(f"  {DAYS[i]}: {h} ч — {status}")
    lines.append("")

    if overloads:
        lines.append(f"Перегруз в дни: {', '.join(overloads)}")
    else:
        lines.append("Перегруза нет — нагрузка в пределах нормы.")

    if gaps:
        lines.append(f"«Окна» (мало часов): {', '.join(gaps)}")
    else:
        lines.append("«Окон» нет — нагрузка распределена ровно.")

    lines.append("")
    lines.append("Предметы:")
    for item in schedule:
        lines.append(f"  - {item['name']} ({DAYS[item['day']]}, {item['hours']} ч)")

    return "\n".join(lines)

def save_report(report_text):
    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write(report_text)
    print(f"Отчёт сохранён в {REPORT_FILE}")

def main():
    print("=" * 40)
    print("  ЗАГРУЗКА НЕДЕЛИ")
    print("  Анализ учебной нагрузки школьника")
    print("=" * 40)

    saved = load_schedule()
    if saved:
        answer = input(f"\nНайден файл {DATA_FILE}. Загрузить? (y/n): ").strip().lower()
        schedule = saved if answer == "y" else input_schedule()
    else:
        schedule = input_schedule()

    if not schedule:
        print("\nНет данных — завершаю.")
        return

    save_schedule(schedule)

    totals = calculate_by_day(schedule)
    report = build_report(schedule, totals)

    print("\n" + report + "\n")
    save_report(report)
    plot_chart(totals)

if __name__ == "__main__":
    main()
```

requirements.txt

```
matplotlib>=3.7
```
