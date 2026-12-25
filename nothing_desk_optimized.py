"""Nothing Desk. Установка: pip install PySide6   Запуск: python nothing_desk.py"""
import sys, os, json, math, time, base64
from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtWidgets import *

HOME = os.path.expanduser("~")
CFG = os.path.join(HOME, ".nothing_desk.json")
ICON = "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"
WHITE, RED = "#ffffff", "#d71921"
FONT = {k: v.split() for k, v in {
    "0": "111 101 101 101 111", "1": "010 110 010 010 111", "2": "111 001 111 100 111",
    "3": "111 001 111 001 111", "4": "101 101 111 001 001", "5": "111 100 111 001 111",
    "6": "111 100 111 101 111", "7": "111 001 001 010 010", "8": "111 101 111 101 111",
    "9": "111 101 111 001 111", ":": "0 1 0 1 0", " ": "00 00 00 00 00", ".": "0 0 0 0 1",
    "N": "10001 11001 10101 10011 10001", "O": "01110 10001 10001 10001 01110",
    "T": "11111 00100 00100 00100 00100", "H": "10001 10001 11111 10001 10001",
    "I": "111 010 010 010 111", "G": "01111 10000 10111 10001 01111"}.items()}
ASSETS = {"logo": "Надпись", "clock": "Точечные часы", "date": "Дата", "ring": "Кольцо",
          "dots": "Круг из точек", "three": "Три точки", "cursor": "Курсор", "code": "Знак </>",
          "line": "Линия", "btn_clock": "Кнопка: часы", "btn_timer": "Кнопка: таймер",
          "btn_stop": "Кнопка: секундомер", "btn_calc": "Кнопка: калькулятор", "btn_note": "Кнопка: заметка"}
EFFECTS = ["Нет", "Пульс", "Мигание", "Вращение", "Парение"]
MODES = ["Волна", "Дыхание", "Сердцебиение", "Сканер", "Выкл"]


def item(kind, x, y, size=1.0, color=WHITE, effect="Нет"):
    return {"kind": kind, "x": x, "y": y, "size": size, "color": color, "effect": effect,
            "neon": True, "text": "NOTHING" if kind == "logo" else ""}


DEFAULT = {"apps": [], "speed": 50, "bright": 100, "mode": "Волна", "power": 60, "grid": 36,
           "dotcolor": WHITE, "neon": False, "glow": 8, "neoncolor": WHITE, "dock": True, "top": False, "icon": 56,
           "note": "", "autostart": False, "fps": 30, "quality": 1, "glow_strength": 45,
           "dock_bg": "#101010", "dock_opacity": 82, "dock_gap": 14, "dock_position": "Снизу",
           "dock_round": 28, "dock_magnify": True, "dock_auto_hide": False,
           "items": [item("logo", .5, .42), item("clock", .5, .2), item("date", .5, .29),
                                 item("three", .5, .52, color=RED, effect="Пульс")] +
           [item(k, .38 + i * .06, .66) for i, k in enumerate(k for k in ASSETS if k.startswith("btn"))]}


def spring(x, v, target, dt, k=260, d=18):
    v += (k * (target - x) - d * v) * dt
    return x + v * dt, v


def app_icon():
    pm = QPixmap()
    pm.loadFromData(base64.b64decode(ICON))
    return pm


def shape(it):
    """Контур элемента с центром в (0, 0)."""
    kind, path = it["kind"], QPainterPath()
    path.setFillRule(Qt.WindingFill)
    dot = lambda x, y, r: path.addEllipse(QPointF(x, y), r, r)
    if kind in ("logo", "clock"):
        text = time.strftime("%H:%M") if kind == "clock" else it["text"].upper()
        step = 14 if kind == "clock" else 11
        glyphs = [FONT.get(c) for c in text]
        width = sum(len(g[0]) + 1 if g else 6 for g in glyphs) - 1
        x = -width * step / 2
        for c, g in zip(text, glyphs):
            if g:
                for j, row in enumerate(g):
                    for i, b in enumerate(row):
                        if b == "1":
                            dot(x + (i + .5) * step, (j - 2) * step, step * .4)
                x += (len(g[0]) + 1) * step
            else:  # буквы вне точечного шрифта
                f = QFont("Consolas")
                f.setPixelSize(step * 6)
                path.addText(x, step * 2.3, f, c)
                x += step * 6
    elif kind == "date":
        f = QFont("Consolas")
        f.setPixelSize(24)
        s = QLocale(QLocale.Russian).toString(QDate.currentDate(), "dddd · d MMMM").upper()
        path.addText(-QFontMetrics(f).horizontalAdvance(s) / 2, 8, f, s)
    elif kind == "ring":
        dot(0, 0, 90)
        path.setFillRule(Qt.OddEvenFill)
        dot(0, 0, 84)
    elif kind == "dots":
        for i in range(36):
            a = i * math.tau / 36
            dot(math.cos(a) * 100, math.sin(a) * 100, 4)
    elif kind == "three":
        for x in (-26, 0, 26):
            dot(x, 0, 7)
    elif kind == "cursor":
        path.addRoundedRect(-4, -60, 8, 120, 4, 4)
    elif kind == "line":
        path.addRoundedRect(-150, -2, 300, 4, 2, 2)
    elif kind == "code":
        for row, cols in enumerate(((2, 8, 10), (1, 7, 11), (0, 6, 12), (1, 5, 11), (2, 4, 10))):
            for c in cols:
                path.addRect((c - 6.5) * 8, (row - 2.5) * 8, 8, 8)
    else:  # значки кнопок
        if kind == "btn_clock":
            path.addRect(-2, -16, 4, 18)
            path.addRect(-2, -2, 14, 4)
        elif kind == "btn_timer":
            for y, n in ((-14, 3), (-7, 2), (0, 1), (7, 2), (14, 3)):
                for i in range(n):
                    dot((i - (n - 1) / 2) * 8, y, 3)
        elif kind == "btn_stop":
            path.addRoundedRect(-11, -11, 22, 22, 4, 4)
        elif kind == "btn_calc":
            for x in (-10, 0, 10):
                for y in (-10, 0, 10):
                    dot(x, y, 3.2)
        else:
            for y, w in ((-10, 28), (-1, 28), (8, 18)):
                path.addRoundedRect(-14, y, w, 4, 2, 2)
    return path


def placed(app, it, w, h):
    t, k = app.t, it["size"] * h / 1080
    hover = app.hover.get(id(it), [1, 0])[0]
    y, angle = it["y"] * h, 0
    if it["effect"] == "Пульс":
        k *= 1 + .1 * math.sin(t * 4)
    elif it["effect"] == "Вращение":
        angle = t * 40
    elif it["effect"] == "Парение":
        y += math.sin(t * 2 + it["x"] * 9) * h * .012
    tr = QTransform()
    tr.translate(it["x"] * w, y)
    tr.rotate(angle)
    tr.scale(k * hover, k * hover)
    return tr


def bounds(app, it, w, h):
    r = QRectF(-42, -42, 84, 84) if it["kind"].startswith("btn") else shape(it).boundingRect()
    return placed(app, it, w, h).mapRect(r)


def render(p, app, w, h):
    c, t = app.cfg, app.t
    p.setRenderHint(QPainter.Antialiasing)
    p.fillRect(QRectF(0, 0, w, h), Qt.black)
    p.setPen(Qt.NoPen)
    quality = max(1, int(c.get("quality", 1)))
    step, power, mode = max(24, int(c["grid"]) * quality), c["power"] / 100, c["mode"]
    beat = max(0, math.sin(t * 6)) ** 8 + .6 * max(0, math.sin(t * 6 - 1.1)) ** 8
    col = QColor(c["dotcolor"])
    for x in range(step // 2, w, step):
        for y in range(step // 2, h, step):
            v = 0
            if mode == "Волна":
                v = max(0, math.sin(math.hypot(x - w / 2, y - h / 2) / 70 - t * 3)) ** 6
            elif mode == "Дыхание":
                v = .5 + .5 * math.sin(t * 1.6)
            elif mode == "Сердцебиение":
                v = min(1, beat)
            elif mode == "Сканер":
                v = max(0, 1 - abs(x - (t * 350 % (w + 400) - 200)) / 160)
            v *= power
            col.setAlphaF(.12 + .6 * v)
            p.setBrush(col)
            p.drawEllipse(QPointF(x, y), 1.5 + v * 2, 1.5 + v * 2)
    for it in c["items"]:
        button = it["kind"].startswith("btn")
        path = shape(it)
        color = QColor(it["color"])
        if it["effect"] == "Мигание":
            color.setAlphaF(.25 + .75 * (math.sin(t * 5) > 0))
        p.save()
        p.setTransform(placed(app, it, w, h), True)
        if button:  # круглая «жидкая» кнопка
            g = QRadialGradient(-14, -20, 80)
            g.setColorAt(0, QColor(255, 255, 255, 80))
            g.setColorAt(1, QColor(255, 255, 255, 18))
            p.setBrush(g)
            rim = QLinearGradient(-42, -42, 42, 42)
            for pos, a in ((0, 220), (.5, 35), (1, 150)):
                rim.setColorAt(pos, QColor(255, 255, 255, a))
            p.setPen(QPen(QBrush(rim), 1.8))
            p.drawEllipse(QPointF(0, 0), 42, 42)
        if c["neon"] and it["neon"]:
            glow = QColor(c["neoncolor"])
            strength = max(8, min(100, int(c.get("glow_strength", 45))))
            glow.setAlpha(int(strength * .42))
            p.strokePath(path, QPen(glow, c["glow"] * 1.35, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            glow.setAlpha(min(210, strength * 2))
            p.strokePath(path, QPen(glow, max(1.0, c["glow"] * .22), Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
        p.fillPath(path, color)
        p.restore()
    p.fillRect(QRectF(0, 0, w, h), QColor(0, 0, 0, int((100 - c["bright"]) * 2.3)))


class Wallpaper(QWidget):
    def __init__(self, app):
        super().__init__(None, Qt.FramelessWindowHint | Qt.Tool | Qt.WindowStaysOnBottomHint
                         | Qt.WindowDoesNotAcceptFocus)
        self.app = app
        self.setMouseTracking(True)

    def paintEvent(self, _):
        render(QPainter(self), self.app, self.width(), self.height())

    def button_at(self, pos):
        for it in reversed(self.app.cfg["items"]):
            if it["kind"].startswith("btn") and bounds(self.app, it, self.width(), self.height()).contains(pos):
                return it

    def mouseMoveEvent(self, e):
        self.app.over = self.button_at(e.position())

    def mousePressEvent(self, e):
        it = self.button_at(e.position())
        if it:
            self.app.hover.setdefault(id(it), [1, 0])[1] = -4
            self.app.open_tool(it["kind"])


class Tool(QWidget):
    def __init__(self, app, kind):
        super().__init__(app.wall, Qt.Tool | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.app, self.kind = app, kind
        self.setStyleSheet("QWidget{background:#0b0b0b;color:white;font:18px Consolas}"
                           "QPushButton,QLineEdit,QSpinBox,QPlainTextEdit{border:1px solid #444;"
                           "border-radius:14px;padding:10px}QPushButton:hover{background:#222}")
        box = QVBoxLayout(self)
        box.setContentsMargins(24, 20, 24, 24)
        close = QPushButton(ASSETS[kind].split(": ")[1].upper() + "   ✕")
        close.clicked.connect(self.close)
        box.addWidget(close)
        self.big = QLabel(alignment=Qt.AlignCenter)
        self.big.setStyleSheet("font:48px Consolas")
        if kind in ("btn_clock", "btn_timer", "btn_stop"):
            box.addWidget(self.big)
        if kind == "btn_timer":
            self.mins = QSpinBox(minimum=1, maximum=600, value=5, suffix=" мин")
            box.addWidget(self.mins)
            self.buttons(box, ("Старт", lambda: setattr(app, "timer_end", time.time() + self.mins.value() * 60)),
                         ("Сброс", lambda: setattr(app, "timer_end", None)))
        elif kind == "btn_stop":
            self.buttons(box, ("Старт / пауза", app.toggle_stopwatch), ("Сброс", app.reset_stopwatch))
        elif kind == "btn_calc":
            edit = QLineEdit(placeholderText="12*(3+4)  затем Enter")
            edit.returnPressed.connect(lambda: self.calc(edit))
            box.addWidget(edit)
        elif kind == "btn_note":
            note = QPlainTextEdit(app.cfg["note"])
            note.textChanged.connect(lambda: app.set("note", note.toPlainText()))
            box.addWidget(note)
        self.resize(340, 260)
        self.move(QGuiApplication.primaryScreen().geometry().center() - self.rect().center())
        self.anim = QPropertyAnimation(self, b"geometry", self, duration=420)
        self.anim.setEasingCurve(QEasingCurve.OutBack)
        end = self.geometry()
        self.anim.setStartValue(end.adjusted(30, 60, -30, 0))
        self.anim.setEndValue(end)
        self.anim.start()
        self.clock = QTimer(self, timeout=self.refresh)
        self.clock.start(100)
        self.refresh()

    def buttons(self, box, *pairs):
        row = QHBoxLayout()
        for text, fn in pairs:
            b = QPushButton(text)
            b.clicked.connect(lambda _=False, f=fn: f())
            row.addWidget(b)
        box.addLayout(row)

    def calc(self, edit):
        s = edit.text().replace(",", ".")
        try:
            if set(s) - set("0123456789.+-*/() ") or "**" in s:
                raise ValueError
            edit.setText(f"{eval(s, {'__builtins__': {}}):.10g}")
        except Exception:
            edit.setText("Ошибка")

    def refresh(self):
        a = self.app
        if self.kind == "btn_clock":
            self.big.setText(time.strftime("%H:%M:%S"))
        elif self.kind == "btn_timer":
            left = max(0, math.ceil(a.timer_end - time.time())) if a.timer_end else 0
            self.big.setText(f"{left // 60:02}:{left % 60:02}")
        elif self.kind == "btn_stop":
            s = a.sw_total + (time.time() - a.sw_start if a.sw_start else 0)
            self.big.setText(f"{int(s // 60):02}:{s % 60:04.1f}")


class Dock(QWidget):
    def __init__(self, app):
        super().__init__(app.wall)
        self.app, self.mouse, self.entries = app, None, []
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setMouseTracking(True)

    def rebuild(self):
        c, icons = self.app.cfg, QFileIconProvider()
        self.entries = [[a["path"], icons.icon(QFileInfo(a["path"])).pixmap(128, 128), 1.0, 0.0]
                        for a in c["apps"]] + [[None, app_icon(), 1.0, 0.0]]
        size = c["icon"]
        area = QGuiApplication.primaryScreen().availableGeometry()
        gap = max(4, int(c.get("dock_gap", 14)))
        w, h = int(len(self.entries) * (size + gap) + size * 2), int(size * 2)
        self.hide()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Tool | Qt.WindowDoesNotAcceptFocus |
                            (Qt.WindowStaysOnTopHint if c["top"] else Qt.WindowType(0)))
        y = area.top() if c.get("dock_position", "Снизу") == "Сверху" else area.bottom() - h
        self.setGeometry(area.center().x() - w // 2, y, w, h)
        self.setVisible(c["dock"])

    def rects(self):
        size = self.app.cfg["icon"]
        gap = max(4, int(self.app.cfg.get("dock_gap", 14)))
        x = (self.width() - sum(e[2] * size + gap for e in self.entries)) / 2 + gap / 2
        for e in self.entries:
            side = e[2] * size
            yield e, QRectF(x, self.height() - 14 - side, side, side)
            x += side + gap

    def step(self, dt):
        for e, r in list(self.rects()):
            near = math.exp(-((self.mouse - r.center().x()) / 80) ** 2) if self.mouse is not None else 0
            target = 1 + (.4 * near if self.app.cfg.get("dock_magnify", True) else 0)
            e[2], e[3] = spring(e[2], e[3], target, dt)
        self.update()

    def paintEvent(self, _):
        p = QPainter(self)
        p.setRenderHints(QPainter.Antialiasing | QPainter.SmoothPixmapTransform)
        size = self.app.cfg["icon"]
        rects = list(self.rects())
        left = rects[0][1].left() - 12
        bg = QColor(self.app.cfg.get("dock_bg", "#101010"))
        bg.setAlpha(max(0, min(100, int(self.app.cfg.get("dock_opacity", 82)))) * 255 // 100)
        p.setPen(QPen(QColor(255, 255, 255, 55), 1))
        p.setBrush(bg)
        y = 8 if self.app.cfg.get("dock_position") == "Сверху" else self.height() - size - 26
        radius = max(4, int(self.app.cfg.get("dock_round", 28)))
        p.drawRoundedRect(QRectF(left, y, rects[-1][1].right() + 12 - left, size + 24), radius, radius)
        for e, r in rects:
            p.drawPixmap(r, e[1], QRectF(e[1].rect()))

    def mouseMoveEvent(self, ev):
        self.mouse = ev.position().x()

    def leaveEvent(self, _):
        self.mouse = None
    def mousePressEvent(self, ev):
        for e, r in self.rects():
            if r.contains(ev.position()):
                e[3] = -5
                if e[0] is None:
                    self.app.open_editor()
                else:
                    QDesktopServices.openUrl(QUrl.fromLocalFile(e[0]))


class Canvas(QWidget):
    def __init__(self, editor):
        super().__init__()
        self.ed, self.drag = editor, False
        self.setMinimumSize(720, 405)

    def view(self):
        s = QGuiApplication.primaryScreen().geometry()
        return s.width(), s.height(), min(self.width() / s.width(), self.height() / s.height())

    def paintEvent(self, _):
        p = QPainter(self)
        w, h, k = self.view()
        p.scale(k, k)
        p.setClipRect(0, 0, w, h)
        render(p, self.ed.app, w, h)
        if self.ed.sel:
            pen = QPen(QColor(RED), 3, Qt.DashLine)
            pen.setDashOffset(-self.ed.app.t * 8)
            p.setPen(pen)
            p.setBrush(Qt.NoBrush)
            p.drawRoundedRect(bounds(self.ed.app, self.ed.sel, w, h).adjusted(-10, -10, 10, 10), 12, 12)

    def mousePressEvent(self, e):
        w, h, k = self.view()
        pos = e.position() / k
        hit = next((i for i in reversed(self.ed.app.cfg["items"])
                    if bounds(self.ed.app, i, w, h).adjusted(-8, -8, 8, 8).contains(pos)), None)
        self.drag = hit is not None
        self.ed.select(hit)

    def mouseMoveEvent(self, e):
        w, h, k = self.view()
        if self.drag and self.ed.sel:
            self.ed.sel["x"] = min(1, max(0, e.position().x() / k / w))
            self.ed.sel["y"] = min(1, max(0, e.position().y() / k / h))

    def mouseReleaseEvent(self, _):
        self.drag = False
        self.ed.app.save()


class Editor(QWidget):
    def __init__(self, app):
        super().__init__()
        self.app, self.sel = app, None
        self.setWindowTitle("Nothing Editor")
        self.setWindowIcon(QIcon(app_icon()))
        self.setStyleSheet("""QWidget{background:#0a0a0a;color:#eee;font:13px Consolas}
            QPushButton,QComboBox,QLineEdit{background:#161616;border:1px solid #333;border-radius:13px;padding:7px 12px}
            QPushButton:hover{border-color:white} QTabBar::tab{padding:9px 14px}
            QTabBar::tab:selected{border-bottom:2px solid #d71921} QTabWidget::pane{border:0}
            QSlider::groove:horizontal{height:2px;background:#444}
            QSlider::handle:horizontal{width:16px;margin:-7px 0;border-radius:8px;background:white}""")
        row = QHBoxLayout(self)
        self.canvas = Canvas(self)
        row.addWidget(self.canvas, 1)
        tabs = QTabWidget()
        tabs.setFixedWidth(300)
        row.addWidget(tabs)

        box = self.page(tabs, "Элементы")
        lib = QComboBox()
        for key, name in ASSETS.items():
            lib.addItem(name, key)
        box.addWidget(lib)
        self.button(box, "+ Добавить", lambda: self.add(item(lib.currentData(), .5, .5)))
        box.addWidget(QLabel("Размер выбранного"))
        self.size = QSlider(Qt.Horizontal, minimum=20, maximum=400, value=100)
        self.size.valueChanged.connect(lambda v: self.change("size", v / 100))
        box.addWidget(self.size)
        self.effect = QComboBox()
        self.effect.addItems(EFFECTS)
        self.effect.textActivated.connect(lambda v: self.change("effect", v))
        box.addWidget(self.effect)
        self.text = QLineEdit(placeholderText="Текст надписи")
        self.text.textEdited.connect(lambda v: self.change("text", v))
        box.addWidget(self.text)
        self.button(box, "Цвет элемента", lambda: self.color(lambda v: self.change("color", v)))
        self.button(box, "Неон элемента вкл/выкл", lambda: self.sel and self.change("neon", not self.sel["neon"]))
        self.button(box, "Копировать", lambda: self.sel and self.add(dict(self.sel, x=min(1, self.sel["x"] + .04))))
        self.button(box, "Удалить", self.delete)

        box = self.page(tabs, "Эффекты")
        self.combo(box, "Пульсация точек", MODES, "mode")
        for name, key, lo, hi in (("Скорость", "speed", 0, 150), ("Яркость", "bright", 10, 100),
                                  ("Сила пульсации", "power", 0, 100), ("Шаг точек", "grid", 24, 80)):
            self.slider(box, name, key, lo, hi)
        self.button(box, "Цвет точек", lambda: self.color(lambda v: app.set("dotcolor", v)))
        self.check(box, "Неон", "neon")
        self.slider(box, "Размер свечения", "glow", 1, 24)
        self.slider(box, "Интенсивность неона", "glow_strength", 8, 100)
        self.button(box, "Цвет неона", lambda: self.color(lambda v: app.set("neoncolor", v)))
        self.slider(box, "Качество / нагрузка (выше = легче)", "quality", 1, 3)

        box = self.page(tabs, "Док")
        self.check(box, "Показывать док", "dock")
        self.check(box, "Поверх всех окон", "top")
        self.slider(box, "Размер значков", "icon", 36, 80)
        self.slider(box, "Расстояние между значками", "dock_gap", 4, 30)
        self.slider(box, "Прозрачность фона дока", "dock_opacity", 10, 100)
        self.slider(box, "Скругление дока", "dock_round", 4, 48)
        self.combo(box, "Положение дока", ["Снизу", "Сверху"], "dock_position")
        self.check(box, "Увеличивать значки при наведении", "dock_magnify")
        self.button(box, "Цвет фона дока", lambda: self.color(lambda v: app.set("dock_bg", v, True)))
        self.button(box, "Добавить программу", self.add_app)
        self.button(box, "Убрать последнюю", lambda: app.set("apps", app.cfg["apps"][:-1], True))

        box = self.page(tabs, "Система")
        self.check(box, "Запускать вместе с системой", "autostart")
        self.combo(box, "Частота обновления", ["20", "30", "40", "60"], "fps")
        self.button(box, "Сбросить настройки", app.reset_settings)
        info = QLabel("Nothing Desk работает в фоне через значок в системном трее.\\nЗакрытие редактора не выключает обои.")
        info.setWordWrap(True)
        box.addWidget(info)
        self.fade = QPropertyAnimation(self, b"windowOpacity", self, duration=350, startValue=0.0, endValue=1.0)

    def page(self, tabs, name):
        w = QWidget()
        box = QVBoxLayout(w)
        box.setAlignment(Qt.AlignTop)
        tabs.addTab(w, name)
        return box

    def button(self, box, text, fn):
        b = QPushButton(text)
        b.clicked.connect(lambda _=False: fn())
        box.addWidget(b)

    def slider(self, box, name, key, lo, hi):
        box.addWidget(QLabel(name))
        s = QSlider(Qt.Horizontal, minimum=lo, maximum=hi, value=self.app.cfg[key])
        s.valueChanged.connect(lambda v: self.app.set(key, v, key in ("icon", "dock_gap", "dock_round", "dock_opacity")))
        box.addWidget(s)

    def combo(self, box, name, values, key):
        box.addWidget(QLabel(name))
        c = QComboBox()
        c.addItems(values)
        c.setCurrentText(str(self.app.cfg[key]))
        c.currentTextChanged.connect(lambda v: self.app.set(key, int(v) if key == "fps" else v, key == "dock_position"))
        box.addWidget(c)

    def check(self, box, name, key):
        c = QCheckBox(name)
        c.setChecked(self.app.cfg[key])
        c.toggled.connect(lambda v: self.app.set(key, v, key in ("dock", "top", "dock_magnify", "dock_auto_hide", "autostart")))
        box.addWidget(c)

    def color(self, apply):
        c = QColorDialog.getColor(parent=self)
        if c.isValid():
            apply(c.name())

    def select(self, it):
        self.sel = None
        if it:
            self.size.setValue(int(it["size"] * 100))
            self.effect.setCurrentText(it["effect"])
            self.text.setText(it["text"])
        self.sel = it

    def change(self, key, value):
        if self.sel:
            self.sel[key] = value
            self.app.save()

    def add(self, it):
        self.app.cfg["items"].append(it)
        self.select(it)
        self.app.save()

    def delete(self):
        if self.sel:
            self.app.cfg["items"].remove(self.sel)
            self.select(None)
            self.app.save()

    def add_app(self):
        path, _ = QFileDialog.getOpenFileName(self, "Выбери программу")
        if path:
            self.app.set("apps", self.app.cfg["apps"] + [{"name": os.path.basename(path), "path": path}], True)

    def showEvent(self, _):
        self.fade.start()


class App:
    def __init__(self):
        self.cfg = json.loads(json.dumps(DEFAULT))
        try:
            old = os.path.join(HOME, ".liquid_desk.json")
            with open(CFG if os.path.exists(CFG) else old, encoding="utf-8") as f:
                data = json.load(f)
            if not os.path.exists(CFG):  # переносим только программы из прошлой версии
                data = {"apps": [a for a in data.get("apps", []) if "://" not in a["path"]]}
            self.cfg.update(data)
        except (OSError, ValueError):
            pass
        self.t, self.last, self.hover, self.over = 0.0, time.time(), {}, None
        self.timer_end, self.sw_start, self.sw_total, self.tool, self.editor = None, None, 0.0, None, None
        self.wall = Wallpaper(self)
        self.wall.setGeometry(QGuiApplication.primaryScreen().geometry())
        self.wall.show()
        self.wall.lower()
        self.dock = Dock(self)
        self.dock.rebuild()
        self.tray = QSystemTrayIcon(QIcon(app_icon()))
        self.menu = QMenu()
        self.menu.addAction("Открыть редактор", self.open_editor)
        self.menu.addAction("Пауза обоев", self.toggle_wallpaper)
        self.menu.addSeparator()
        self.menu.addAction("Выход", QApplication.quit)
        self.tray.setContextMenu(self.menu)
        self.tray.show()
        self.clock = QTimer(timeout=self.tick)
        self.clock.start(max(16, int(1000 / max(10, int(self.cfg.get("fps", 30))))) )

    def toggle_wallpaper(self):
        self.wall.setVisible(not self.wall.isVisible())

    def reset_settings(self):
        answer = QMessageBox.question(self.editor, "Nothing Desk", "Сбросить настройки к стандартным?")
        if answer == QMessageBox.Yes:
            self.cfg = json.loads(json.dumps(DEFAULT))
            self.save()
            self.dock.rebuild()
            self.editor.close()
            self.editor = None
            self.open_editor()

    def tick(self):
        now = time.time()
        dt, self.last = min(now - self.last, .05), now
        self.t += dt * self.cfg["speed"] / 50
        for it in self.cfg["items"]:
            s = self.hover.setdefault(id(it), [1, 0])
            s[0], s[1] = spring(s[0], s[1], 1.15 if it is self.over else 1, dt)
        if self.timer_end and now >= self.timer_end:
            self.timer_end = None
            QApplication.beep()
            self.tray.showMessage("Nothing", "Таймер закончился")
        self.wall.update()
        self.dock.step(dt)
        if self.editor and self.editor.isVisible():
            self.editor.canvas.update()

    def toggle_stopwatch(self):
        if self.sw_start:
            self.sw_total += time.time() - self.sw_start
            self.sw_start = None
        else:
            self.sw_start = time.time()

    def reset_stopwatch(self):
        self.sw_start, self.sw_total = None, 0.0

    def set(self, key, value, rebuild=False):
        self.cfg[key] = value
        self.save()
        if key == "fps":
            self.clock.setInterval(max(16, int(1000 / max(10, int(value)))))
        if key == "autostart":
            configure_autostart(bool(value))
        if rebuild:
            self.dock.rebuild()

    def save(self):
        tmp = CFG + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(self.cfg, f, ensure_ascii=False, indent=2)
        os.replace(tmp, CFG)

    def open_tool(self, kind):
        if self.tool:
            self.tool.close()
        self.tool = Tool(self, kind)
        self.tool.show()
        self.tool.activateWindow()

    def open_editor(self):
        self.editor = self.editor or Editor(self)
        self.editor.show()
        self.editor.raise_()
        self.editor.activateWindow()


if __name__ == "__main__":
    qt = QApplication(sys.argv)
    qt.setQuitOnLastWindowClosed(False)
    qt.setApplicationName("Nothing Desk")
    qt.setWindowIcon(QIcon(app_icon()))
    app = App()
    # При обычном запуске показываем редактор; при старте из автозагрузки — сразу в фон.
    if "--background" not in sys.argv:
        app.open_editor()
    sys.exit(qt.exec())
