"""
Not Defteri Uygulaması - Kivy ile Android APK
"""

import json
import os
from datetime import datetime

from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.modalview import ModalView
from kivy.uix.recycleview import RecycleView
from kivy.uix.recycleview.views import RecycleDataViewBehavior
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.widget import Widget
from kivy.utils import get_color_from_hex

# Renkler
PRIMARY = get_color_from_hex("#6200EE")
PRIMARY_DARK = get_color_from_hex("#3700B3")
ACCENT = get_color_from_hex("#03DAC6")
BACKGROUND = get_color_from_hex("#F5F5F5")
SURFACE = get_color_from_hex("#FFFFFF")
ERROR = get_color_from_hex("#B00020")
TEXT_PRIMARY = get_color_from_hex("#212121")
TEXT_SECONDARY = get_color_from_hex("#757575")
DIVIDER = get_color_from_hex("#BDBDBD")

NOTES_FILE = "notes.json"


def load_notes():
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_notes(notes):
    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)


# ── Kart bileşeni ──────────────────────────────────────────────────────────────

class NoteCard(BoxLayout):
    def __init__(self, note, on_open, on_delete, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = [dp(16), dp(12)]
        self.spacing = dp(6)
        self.size_hint_y = None
        self.height = dp(110)

        from kivy.graphics import Color, RoundedRectangle
        with self.canvas.before:
            Color(*SURFACE)
            self.rect = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(12)])
        self.bind(pos=self._update_rect, size=self._update_rect)

        # Başlık satırı
        top_row = BoxLayout(size_hint_y=None, height=dp(28))
        title_lbl = Label(
            text=note["title"] or "Başlıksız",
            color=TEXT_PRIMARY,
            font_size=dp(16),
            bold=True,
            halign="left",
            valign="middle",
            size_hint_x=0.75,
        )
        title_lbl.bind(size=title_lbl.setter("text_size"))
        top_row.add_widget(title_lbl)

        date_lbl = Label(
            text=note.get("date", ""),
            color=TEXT_SECONDARY,
            font_size=dp(11),
            halign="right",
            valign="middle",
            size_hint_x=0.25,
        )
        date_lbl.bind(size=date_lbl.setter("text_size"))
        top_row.add_widget(date_lbl)
        self.add_widget(top_row)

        # İçerik önizlemesi
        preview = note["content"][:80] + ("…" if len(note["content"]) > 80 else "")
        preview_lbl = Label(
            text=preview,
            color=TEXT_SECONDARY,
            font_size=dp(13),
            halign="left",
            valign="top",
            size_hint_y=None,
            height=dp(38),
        )
        preview_lbl.bind(size=preview_lbl.setter("text_size"))
        self.add_widget(preview_lbl)

        # Butonlar
        btn_row = BoxLayout(size_hint_y=None, height=dp(28), spacing=dp(8))
        btn_row.add_widget(Widget())

        open_btn = Button(
            text="Aç",
            size_hint=(None, None),
            size=(dp(70), dp(26)),
            background_normal="",
            background_color=PRIMARY,
            color=SURFACE,
            font_size=dp(12),
        )
        open_btn.bind(on_release=lambda *_: on_open(note))
        btn_row.add_widget(open_btn)

        del_btn = Button(
            text="Sil",
            size_hint=(None, None),
            size=(dp(70), dp(26)),
            background_normal="",
            background_color=ERROR,
            color=SURFACE,
            font_size=dp(12),
        )
        del_btn.bind(on_release=lambda *_: on_delete(note))
        btn_row.add_widget(del_btn)
        self.add_widget(btn_row)

    def _update_rect(self, *_):
        self.rect.pos = self.pos
        self.rect.size = self.size


# ── Düzenleyici ekranı ────────────────────────────────────────────────────────

class NoteEditor(ModalView):
    def __init__(self, note=None, on_save=None, **kwargs):
        super().__init__(**kwargs)
        self.on_save_cb = on_save
        self.note = note or {"id": None, "title": "", "content": "", "date": ""}
        self.background_color = [0, 0, 0, 0.5]
        self.size_hint = (0.95, 0.85)

        root = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(10))
        from kivy.graphics import Color, RoundedRectangle
        with root.canvas.before:
            Color(*SURFACE)
            self.bg_rect = RoundedRectangle(pos=root.pos, size=root.size, radius=[dp(16)])
        root.bind(pos=lambda *_: setattr(self.bg_rect, "pos", root.pos),
                  size=lambda *_: setattr(self.bg_rect, "size", root.size))

        # Üst bar
        bar = BoxLayout(size_hint_y=None, height=dp(48))
        title_lbl = Label(
            text="Notu Düzenle" if self.note["id"] else "Yeni Not",
            color=TEXT_PRIMARY,
            font_size=dp(18),
            bold=True,
            halign="left",
            valign="middle",
        )
        title_lbl.bind(size=title_lbl.setter("text_size"))
        bar.add_widget(title_lbl)

        close_btn = Button(
            text="✕",
            size_hint=(None, None),
            size=(dp(40), dp(40)),
            background_normal="",
            background_color=DIVIDER,
            color=TEXT_PRIMARY,
            font_size=dp(18),
        )
        close_btn.bind(on_release=lambda *_: self.dismiss())
        bar.add_widget(close_btn)
        root.add_widget(bar)

        # Başlık alanı
        self.title_input = TextInput(
            text=self.note["title"],
            hint_text="Başlık",
            multiline=False,
            size_hint_y=None,
            height=dp(48),
            font_size=dp(15),
            foreground_color=TEXT_PRIMARY,
            background_color=BACKGROUND,
            padding=[dp(12), dp(12)],
        )
        root.add_widget(self.title_input)

        # İçerik alanı
        self.content_input = TextInput(
            text=self.note["content"],
            hint_text="Notunuzu buraya yazın…",
            multiline=True,
            font_size=dp(14),
            foreground_color=TEXT_PRIMARY,
            background_color=BACKGROUND,
            padding=[dp(12), dp(12)],
        )
        root.add_widget(self.content_input)

        # Kaydet butonu
        save_btn = Button(
            text="Kaydet",
            size_hint_y=None,
            height=dp(48),
            background_normal="",
            background_color=PRIMARY,
            color=SURFACE,
            font_size=dp(16),
            bold=True,
        )
        save_btn.bind(on_release=self._save)
        root.add_widget(save_btn)

        self.add_widget(root)

    def _save(self, *_):
        title = self.title_input.text.strip()
        content = self.content_input.text.strip()
        if not content:
            return
        updated = {
            "id": self.note["id"] or datetime.now().isoformat(),
            "title": title,
            "content": content,
            "date": datetime.now().strftime("%d.%m.%Y"),
        }
        if self.on_save_cb:
            self.on_save_cb(updated)
        self.dismiss()


# ── Ana ekran ─────────────────────────────────────────────────────────────────

class NotesScreen(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.notes = load_notes()

        from kivy.graphics import Color, Rectangle
        with self.canvas.before:
            Color(*BACKGROUND)
            self.bg = Rectangle(pos=self.pos, size=self.size)
        self.bind(pos=lambda *_: setattr(self.bg, "pos", self.pos),
                  size=lambda *_: setattr(self.bg, "size", self.size))

        # Üst başlık
        header = BoxLayout(
            orientation="horizontal",
            size_hint=(1, None),
            height=dp(56),
            pos_hint={"top": 1},
            padding=[dp(16), 0],
        )
        from kivy.graphics import Color, Rectangle
        with header.canvas.before:
            Color(*PRIMARY)
            self.header_rect = Rectangle(pos=header.pos, size=header.size)
        header.bind(pos=lambda *_: setattr(self.header_rect, "pos", header.pos),
                    size=lambda *_: setattr(self.header_rect, "size", header.size))

        header_lbl = Label(
            text="Not Defteri",
            color=SURFACE,
            font_size=dp(20),
            bold=True,
            halign="left",
            valign="middle",
        )
        header_lbl.bind(size=header_lbl.setter("text_size"))
        header.add_widget(header_lbl)
        self.add_widget(header)

        # Arama çubuğu
        search_box = BoxLayout(
            size_hint=(1, None),
            height=dp(48),
            pos_hint={"top": 0.88},
            padding=[dp(12), dp(4)],
        )
        self.search_input = TextInput(
            hint_text="Ara…",
            multiline=False,
            font_size=dp(14),
            foreground_color=TEXT_PRIMARY,
            background_color=SURFACE,
            padding=[dp(10), dp(10)],
        )
        self.search_input.bind(text=self._on_search)
        search_box.add_widget(self.search_input)
        self.add_widget(search_box)

        # Notlar listesi
        self.scroll = ScrollView(
            size_hint=(1, None),
            pos_hint={"top": 0.80},
        )
        self.bind(height=self._update_scroll_height)

        self.list_layout = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            spacing=dp(10),
            padding=[dp(12), dp(8)],
        )
        self.list_layout.bind(minimum_height=self.list_layout.setter("height"))
        self.scroll.add_widget(self.list_layout)
        self.add_widget(self.scroll)

        # Boş durum etiketi
        self.empty_lbl = Label(
            text="Henüz not yok.\nSağ alttaki + butonuna dokunun.",
            color=TEXT_SECONDARY,
            font_size=dp(15),
            halign="center",
            valign="middle",
            size_hint=(1, None),
            height=dp(80),
            pos_hint={"center_x": 0.5, "center_y": 0.45},
        )
        self.empty_lbl.bind(size=self.empty_lbl.setter("text_size"))
        self.add_widget(self.empty_lbl)

        # FAB (Yeni not butonu)
        fab = Button(
            text="+",
            size_hint=(None, None),
            size=(dp(56), dp(56)),
            pos_hint={"right": 0.95, "y": 0.03},
            background_normal="",
            background_color=ACCENT,
            color=TEXT_PRIMARY,
            font_size=dp(28),
            bold=True,
        )
        fab.bind(on_release=lambda *_: self._open_editor())
        self.add_widget(fab)

        self._render_notes(self.notes)

    def _update_scroll_height(self, *_):
        self.scroll.height = self.height * 0.80 - dp(56)

    def _render_notes(self, notes):
        self.list_layout.clear_widgets()
        self.empty_lbl.opacity = 0 if notes else 1
        for note in reversed(notes):
            card = NoteCard(
                note=note,
                on_open=self._open_editor,
                on_delete=self._delete_note,
            )
            self.list_layout.add_widget(card)

    def _on_search(self, instance, value):
        query = value.lower().strip()
        if not query:
            self._render_notes(self.notes)
            return
        filtered = [
            n for n in self.notes
            if query in n["title"].lower() or query in n["content"].lower()
        ]
        self._render_notes(filtered)

    def _open_editor(self, note=None):
        editor = NoteEditor(note=note, on_save=self._save_note)
        editor.open()

    def _save_note(self, updated):
        existing = next((n for n in self.notes if n["id"] == updated["id"]), None)
        if existing:
            self.notes = [updated if n["id"] == updated["id"] else n for n in self.notes]
        else:
            self.notes.append(updated)
        save_notes(self.notes)
        self._render_notes(self.notes)
        self.search_input.text = ""

    def _delete_note(self, note):
        self.notes = [n for n in self.notes if n["id"] != note["id"]]
        save_notes(self.notes)
        self._render_notes(self.notes)


# ── Uygulama ──────────────────────────────────────────────────────────────────

class NotesApp(App):
    title = "Not Defteri"

    def build(self):
        Window.clearcolor = BACKGROUND
        return NotesScreen()


if __name__ == "__main__":
    NotesApp().run()
