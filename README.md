# ❄️ Snowfall (Terminal Snowfall with Parallax)

**Snowfall** — это бесконечный консольный снегопад с эффектом трехмерного параллакса (глубины резкости) на Python. Снежинки распределяются по слоям глубины `z` (от 0 до 1): ближние крупнее, ярче и движутся быстрее, тогда как дальние – мельче, тусклее и медленнее реагируют на порывы плавно колеблющегося ветра. Симуляция поддерживает 5 тем оформления с динамической сменой цветов.

**Snowfall** is a terminal-based infinite snowfall simulation written in Python, featuring real-time 3D parallax depth layers. Snowflakes are distributed along depth axis `z` (from 0 to 1): closer flakes are larger, brighter, fall faster, and shift quickly with the oscillating wind, while farther ones are smaller, dimmer, and fall slowly. The project supports 5 color themes with instant on-the-fly switching.

---

## ✨ Особенности / Features

*   **3D-параллакс глубины / Parallax Depth layers**:
    *   Снежинки разделены на слои по дальности.
    *   Снос по ветру и вертикальное падение масштабируются по глубине `z`: ближний снег улетает в сторону мгновенно, дальний – слегка колышется.
    *   Символы меняются по мере приближения: от мелких точек `.` и `·` до звездочек `*` и крупных хлопьев `•`.
*   **Циклический перенос / Density Preservation**: Снежинки, унесенные ветром за боковые края экрана, циклически возвращаются с противоположного бока (`x % width`), поддерживая стабильную плотность снегопада.
*   **5 цветовых тем / 5 Color Themes**:
    1.  White (Классический белый зимний снег)
    2.  Blue (Холодные голубые и бирюзовые оттенки)
    3.  Silver (Серебряно-металлический снегопад)
    4.  Gold (Новогодний золотисто-оранжевый снег)
    5.  Rainbow (Радужный снегопад — каждая снежинка имеет свой HSL цвет)
*   **Сверхбыстрый рендеринг / Flicker-free Performance**: Сборка кадра в единую строку в памяти, вывод одним вызовом `sys.stdout.write` и пропуск раскраски пустых зон для убирания мерцания в CMD/PowerShell.

---

## 🚀 Быстрый старт / Quick Start

1.  Убедитесь, что у вас установлен Python 3.
    Ensure you have Python 3 installed.
2.  Запустите программу через файл **`run.bat`** (или выполните команду `python snow.py` в консоли).
    Run the simulation via **`run.bat`** (or execute `python snow.py` in your terminal).
3.  **Клавиши управления / Controls**:
    *   `1` – `5` : Сменить тему снегопада (Switch color theme).
    *   `+` / `-` : Увеличить / уменьшить амплитуду ветра (Increase / decrease wind speed).
    *   `Пробел / Spacebar` : Пауза / продолжение снегопада (Pause / Resume).
    *   `Q` / `ESC` : Выход (Quit).

---

## 🛠️ Настройка / Configuration (`config.txt`)

Настраивайте параметры снегопада в файле `config.txt`:
Configure the snowfall settings in the `config.txt` file:

*   `theme`: Номер стартовой темы (1–5).
*   `flake_count`: Количество снежинок на экране (от 10 до 500).
*   `wind_speed`: Максимальная сила ветра (амплитуда колебания).
*   `fall_speed`: Базовая скорость падения снега.

---

## 📄 Лицензия / License

Этот проект распространяется под свободной лицензией **MIT License**. Подробнее см. в файле `LICENSE`.
This project is licensed under the **MIT License** - see the `LICENSE` file for details.
