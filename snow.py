import os
import sys
import time
import math
import msvcrt
import random

# Включаем поддержку UTF-8 и ANSI цветов / Enable UTF-8 and ANSI escape codes on Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
os.system('')

# ANSI коды управления экраном / Console control sequences
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"
CURSOR_HOME = "\033[H"
CLEAR_SCREEN = "\033[2J"
COLOR_RESET = "\033[0m"

def hsl_to_rgb(h, s, l):
    """
    Конвертирует HSL цвет в RGB.
    Converts HSL to RGB.
    """
    h = h / 360.0
    s = s / 100.0
    l = l / 100.0
    if s == 0.0:
        r = g = b = l
    else:
        def hue_to_rgb(p, q, t):
            if t < 0.0: t += 1.0
            if t > 1.0: t -= 1.0
            if t < 1.0/6.0: return p + (q - p) * 6.0 * t
            if t < 1.0/2.0: return q
            if t < 2.0/3.0: return p + (q - p) * (2.0/3.0 - t) * 6.0
            return p

        q = l * (1.0 + s) if l < 0.5 else l + s - l * s
        p = 2.0 * l - q
        r = hue_to_rgb(p, q, h + 1.0/3.0)
        g = hue_to_rgb(p, q, h)
        b = hue_to_rgb(p, q, h - 1.0/3.0)
        
    return int(r * 255), int(g * 255), int(b * 255)

# Таблица предвычисленных цветов радуги для ускорения рендеринга
# Precomputed rainbow lookup table for fast rendering
RAINBOW_LUT = [hsl_to_rgb(i, 100, 50) for i in range(360)]

def load_config():
    """
    Парсит config.txt и загружает настройки.
    Parses config.txt and returns settings dict.
    """
    cfg = {
        'theme': 1,
        'flake_count': 150,
        'wind_speed': 1.5,
        'fall_speed': 0.8
    }
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(script_dir, "config.txt")
    
    if os.path.exists(config_path):
        try:
            with open(config_path, "r", encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith('#'):
                        continue
                    if '=' in line:
                        key, val = line.split('=', 1)
                        key = key.strip().lower()
                        val = val.strip()
                        
                        if key == 'theme':
                            cfg['theme'] = max(1, min(5, int(val)))
                        elif key == 'flake_count':
                            cfg['flake_count'] = max(10, min(500, int(val)))
                        elif key == 'wind_speed':
                            cfg['wind_speed'] = float(val)
                        elif key == 'fall_speed':
                            cfg['fall_speed'] = float(val)
        except Exception:
            pass
    return cfg

class Snowflake:
    """
    Класс снежинки с поддержкой параллакса.
    Represents a snowflake particle with parallax depth parameters.
    """
    def __init__(self, width, height, fall_speed, theme_id):
        self.x = random.uniform(0, width - 1)
        # Равномерно распределяем снежинки по высоте при запуске
        self.y = random.uniform(-height, height)
        self.z = random.uniform(0.0, 1.0)
        self.vy = fall_speed * (0.8 + random.uniform(-0.15, 0.15))
        self.char = self._get_char()
        self.base_color = self._get_base_color(theme_id)
        
    def _get_char(self):
        # Назначаем символ в зависимости от глубины z (эффект фокусировки)
        if self.z < 0.25:
            return '.'
        elif self.z < 0.5:
            return '·'
        elif self.z < 0.75:
            return '*'
        else:
            return '•'
            
    def _get_base_color(self, theme_id):
        if theme_id == 1:    # White (Белый)
            return (255, 255, 255)
        elif theme_id == 2:  # Blue (Голубой)
            # Интерполируем темно-синий -> бирюзовый по глубине z
            return (
                int(0 + 100 * self.z),
                int(50 + 190 * self.z),
                int(150 + 105 * self.z)
            )
        elif theme_id == 3:  # Silver (Серебряный)
            return (
                int(80 + 120 * self.z),
                int(90 + 130 * self.z),
                int(110 + 145 * self.z)
            )
        elif theme_id == 4:  # Gold (Золотой)
            # Золотисто-оранжевый новогодний градиент
            return (
                int(150 + 105 * self.z),
                int(80 + 140 * self.z),
                int(20 + 30 * self.z)
            )
        else:                # Rainbow (Радужный)
            hue = random.randint(0, 359)
            return RAINBOW_LUT[hue]
            
    def update_theme(self, theme_id):
        """
        Обновляет цвет снежинки при смене темы на лету.
        """
        self.base_color = self._get_base_color(theme_id)
            
    def get_color(self):
        """
        Вычисляет цвет с учетом яркости глубины (затухание вдали).
        """
        scale = 0.3 + 0.7 * self.z
        return (
            int(self.base_color[0] * scale),
            int(self.base_color[1] * scale),
            int(self.base_color[2] * scale)
        )
        
    def reset(self, width, theme_id, fall_speed):
        """
        Сбрасывает снежинку наверх с новыми параметрами.
        """
        self.x = random.uniform(0, width - 1)
        self.y = random.uniform(-5, 0)
        self.z = random.uniform(0.0, 1.0)
        self.vy = fall_speed * (0.8 + random.uniform(-0.15, 0.15))
        self.char = self._get_char()
        self.base_color = self._get_base_color(theme_id)

def main():
    # Очищаем консоль и скрываем курсор / Clear screen and hide cursor
    sys.stdout.write(CLEAR_SCREEN)
    sys.stdout.write(HIDE_CURSOR)
    sys.stdout.flush()
    
    # Загружаем настройки / Load settings
    cfg = load_config()
    theme_id = cfg['theme']
    last_config_theme = cfg['theme']
    
    # Запуск снежинок / Generate initial snowflakes array
    width, height = 80, 25
    try:
        width, height = os.get_terminal_size()
    except Exception:
        pass
        
    flakes = [Snowflake(width, height, cfg['fall_speed'], theme_id) for _ in range(cfg['flake_count'])]
    
    # Параметры анимации / Animation variables
    t = 0.0
    prev_width, prev_height = 0, 0
    paused = False
    global_wind_mult = 1.0
    frame_count = 0
    
    try:
        while True:
            # Чтение клавиатуры (неблокирующее) / Non-blocking key poll
            if msvcrt.kbhit():
                ch = msvcrt.getch()
                if ch == b'\x1b' or ch in (b'q', b'Q', b'\x03'): # ESC, q, Ctrl+C
                    break
                elif ch == b' ':
                    paused = not paused
                elif ch in (b'+', b'='):
                    global_wind_mult = min(4.0, global_wind_mult + 0.1)
                elif ch in (b'-', b'_'):
                    global_wind_mult = max(0.0, global_wind_mult - 0.1)
                elif ch in (b'1', b'2', b'3', b'4', b'5'):
                    theme_id = int(ch.decode('utf-8'))
                    last_config_theme = theme_id
                    # Обновляем цвета у всех живых снежинок сразу
                    # Apply colors to active flakes immediately
                    for f in flakes:
                        f.update_theme(theme_id)
            
            # Читаем конфиг раз в две секунды / Poll config file periodically
            frame_count += 1
            if frame_count % 60 == 0:
                new_cfg = load_config()
                
                # Если тема изменилась в файле, переопределяем и перекрашиваем
                if new_cfg['theme'] != last_config_theme:
                    theme_id = new_cfg['theme']
                    last_config_theme = new_cfg['theme']
                    for f in flakes:
                        f.update_theme(theme_id)
                        
                # Если изменилось количество снежинок, пересоздаем массив
                # Re-allocate snowflakes if count changes
                if new_cfg['flake_count'] != len(flakes):
                    flakes = [Snowflake(width, height, new_cfg['fall_speed'], theme_id) for _ in range(new_cfg['flake_count'])]
                    
                cfg = new_cfg
                
            # Размеры терминала / Get current terminal size
            try:
                width, height = os.get_terminal_size()
            except Exception:
                width, height = 80, 25
                
            if width < 5 or height < 5:
                sys.stdout.write(CURSOR_HOME + "Terminal window too small / Окно слишком мало")
                sys.stdout.flush()
                time.sleep(0.1)
                continue
                
            # Очистка экрана при ресайзе консоли
            if width != prev_width or height != prev_height:
                sys.stdout.write(CLEAR_SCREEN)
                sys.stdout.flush()
                prev_width = width
                prev_height = height
                
            # Расчет силы колеблющегося ветра / Compute horizontal wind force
            # Ветер колеблется по синусу / Wind oscillates slowly over time
            wind = math.sin(t * 0.1) * cfg['wind_speed'] * global_wind_mult
            
            if not paused:
                # Обновляем позиции снежинок / Update snowflake positions
                for f in flakes:
                    # Вертикальная скорость зависит от базовой скорости падения и глубины (эффект глубины)
                    # Fall speed scales with depth z
                    f.y += f.vy * (0.5 + f.z * 0.5)
                    
                    # Горизонтальный снос ветром зависит от силы ветра и глубины (эффект параллакса)
                    # Wind displacement scales with depth z (parallax effect)
                    f.x += wind * f.z
                    
                    # Циклический перенос по краям / Horizontal wrap-around
                    f.x = f.x % width
                    
                    # Сброс снежинки наверх при выходе за нижнюю границу
                    if f.y >= height:
                        f.reset(width, theme_id, cfg['fall_speed'])
            
            # Строим сетку кадра / Compile frame buffer matrix
            grid = [[(None, ' ') for _ in range(width)] for _ in range(height)]
            for f in flakes:
                px, py = int(f.x), int(f.y)
                if 0 <= px < width and 0 <= py < height:
                    # Ближние снежинки перекрывают дальние
                    # Closer flakes overlay farther ones in cells
                    existing_color, existing_char = grid[py][px]
                    if existing_char == ' ' or f.z > 0.5:
                        grid[py][px] = (f.get_color(), f.char)
                        
            # Сборка кадра в строку без мерцания / Flicker-free string serialization
            lines = []
            for y in range(height):
                row_parts = []
                current_color = None
                
                for x in range(width):
                    color, char = grid[y][x]
                    
                    # Оптимизация пробелов: пропускаем раскраску пустоты
                    if char == ' ':
                        if current_color is not None:
                            row_parts.append(COLOR_RESET)
                            current_color = None
                        row_parts.append(' ')
                    else:
                        if color != current_color:
                            row_parts.append(f"\033[38;2;{color[0]};{color[1]};{color[2]}m")
                            current_color = color
                        row_parts.append(char)
                        
                if current_color is not None:
                    row_parts.append(COLOR_RESET)
                lines.append("".join(row_parts))
                
            frame = "\n".join(lines)
            sys.stdout.write(CURSOR_HOME + frame)
            sys.stdout.flush()
            
            # Обновление времени / Time increment
            if not paused:
                t += 0.05
                
            time.sleep(0.03)  # ~33 FPS
            
    except KeyboardInterrupt:
        pass
    finally:
        # Восстановление консоли / Restore terminal states
        sys.stdout.write(CLEAR_SCREEN)
        sys.stdout.write(CURSOR_HOME)
        sys.stdout.write(SHOW_CURSOR)
        sys.stdout.flush()

if __name__ == '__main__':
    main()
