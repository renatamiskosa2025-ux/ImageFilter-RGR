"""Desktop image editor with live controls and automatic PNG export."""
from concurrent.futures import Future, ThreadPoolExecutor
from pathlib import Path
import os
import tempfile
import tkinter as tk
from tkinter import filedialog, messagebox, ttk

import numpy as np
from PIL import Image, ImageOps, ImageTk

from .filters import adjust_brightness, adjust_contrast, gaussian_blur, grayscale, invert


def _render(image: np.ndarray, brightness: float, contrast: float, blur: float,
            gray: bool, negative: bool) -> np.ndarray:
    """Apply the selected settings to the original RGB array."""
    result = adjust_brightness(image, brightness)
    result = adjust_contrast(result, contrast)
    if blur:
        result = gaussian_blur(result, blur)
    if gray:
        result = grayscale(result)
    if negative:
        result = invert(result)
    return result


def _save_new(image: np.ndarray, source: Path) -> Path:
    """Create a unique PNG next to the source without overwriting any file."""
    index = 0
    while True:
        suffix = "_filtered" if index == 0 else f"_filtered_{index}"
        target = source.with_name(source.stem + suffix + ".png")
        try:
            stream = target.open("xb")
        except FileExistsError:
            index += 1
            continue
        try:
            with stream:
                Image.fromarray(image).save(stream, format="PNG")
        except Exception:
            target.unlink(missing_ok=True)
            raise
        return target


def _replace_png(image: np.ndarray, target: Path) -> None:
    """Replace an explicitly selected output atomically."""
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=target.parent, suffix=".png", delete=False) as stream:
            temporary = Path(stream.name)
            Image.fromarray(image).save(stream, format="PNG")
        os.replace(temporary, target)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


class _Editor:
    """Manage the Tk window and background image processing."""

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        root.title("Image Filter — редактор зображень")
        root.geometry("1020x780")
        root.minsize(720, 610)
        self.source: Path | None = None
        self.output: Path | None = None
        self.original: np.ndarray | None = None
        self.result: np.ndarray | None = None
        self.pool = ThreadPoolExecutor(max_workers=1, thread_name_prefix="image-filter")
        self.future: Future | None = None
        self.pending: str | None = None
        self.generation = 0
        self.photos: list[ImageTk.PhotoImage] = []
        self.last_settings: tuple | None = None
        self.rendered_settings: tuple | None = None
        self.auto = tk.BooleanVar(value=True)
        self.gray = tk.BooleanVar(value=False)
        self.negative = tk.BooleanVar(value=False)
        self.status = tk.StringVar(value="Оберіть фото, щоб почати.")
        self.values = [tk.DoubleVar(value=1), tk.DoubleVar(value=1), tk.DoubleVar(value=0)]
        self.numbers = [tk.StringVar(value="1.0"), tk.StringVar(value="1.0"), tk.StringVar(value="0.0")]
        self._build()
        root.protocol("WM_DELETE_WINDOW", self._close)
        root.after(100, self._poll)

    def _build(self) -> None:
        style = ttk.Style(self.root)
        style.configure("Title.TLabel", font=("TkDefaultFont", 19, "bold"))
        frame = ttk.Frame(self.root, padding=16)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Image Filter", style="Title.TLabel").pack(anchor="w")
        ttk.Label(frame, text="Відкрийте фото та змінюйте параметри в реальному часі.").pack(anchor="w", pady=(2, 10))
        actions = ttk.Frame(frame)
        actions.pack(fill="x", pady=(0, 10))
        ttk.Button(actions, text="Відкрити фото", command=self._open).pack(side="left")
        ttk.Button(actions, text="Зберегти як…", command=self._save_as).pack(side="left", padx=8)
        ttk.Button(actions, text="Скинути", command=self._reset).pack(side="left")
        preview = ttk.Frame(frame)
        preview.pack(fill="both", expand=True)
        preview.columnconfigure((0, 1), weight=1, uniform="preview")
        preview.rowconfigure(1, weight=1)
        self.canvases = []
        for col, title in enumerate(("Оригінал", "Результат")):
            ttk.Label(preview, text=title).grid(row=0, column=col, sticky="w", padx=5)
            canvas = tk.Canvas(preview, background="#20242a", highlightthickness=0, width=300, height=240)
            canvas.grid(row=1, column=col, sticky="nsew", padx=5, pady=5)
            canvas.bind("<Configure>", lambda event: self._draw())
            self.canvases.append(canvas)
        controls = ttk.LabelFrame(frame, text="Налаштування", padding=10)
        controls.pack(fill="x", pady=(10, 4))
        controls.columnconfigure(1, weight=1)
        for i, (label, low, high, step) in enumerate((
            ("Яскравість", 0, 3, 0.1), ("Контраст", 0, 3, 0.1), ("Розмиття", 0, 20, 0.5)
        )):
            ttk.Label(controls, text=label, width=13).grid(row=i, column=0, sticky="w")
            ttk.Scale(controls, from_=low, to=high, variable=self.values[i],
                      command=lambda value, i=i: self._scale(i, value)).grid(
                          row=i, column=1, sticky="ew", padx=8, pady=4)
            spin = ttk.Spinbox(controls, from_=low, to=high, increment=step, width=7,
                               textvariable=self.numbers[i], command=lambda i=i: self._number(i))
            spin.grid(row=i, column=2)
            spin.bind("<Return>", lambda event, i=i: self._number(i))
            spin.bind("<FocusOut>", lambda event, i=i: self._number(i))
        toggles = ttk.Frame(controls)
        toggles.grid(row=3, column=0, columnspan=3, sticky="w", pady=(5, 0))
        for label, var in (("Чорно-біле", self.gray), ("Інверсія", self.negative),
                           ("Автозбереження поруч із фото", self.auto)):
            ttk.Checkbutton(toggles, text=label, variable=var, command=self._schedule).pack(side="left", padx=(0, 12))
        ttk.Label(frame, textvariable=self.status, wraplength=930).pack(anchor="w", pady=(6, 0))

    def _scale(self, i: int, value: str) -> None:
        rounded = round(float(value), 1)
        self.numbers[i].set(f"{rounded:.1f}")
        self._schedule()

    def _number(self, i: int) -> None:
        high = 20 if i == 2 else 3
        try:
            value = float(self.numbers[i].get().replace(",", "."))
            if not 0 <= value <= high:
                raise ValueError
        except ValueError:
            self.status.set(f"Введіть число від 0 до {high}.")
            self.numbers[i].set(f"{self.values[i].get():.1f}")
            return
        value = round(value, 1)
        self.numbers[i].set(f"{value:.1f}")
        if self.values[i].get() != value:
            self.values[i].set(value)
            self._schedule()

    def _open(self) -> None:
        filename = filedialog.askopenfilename(
            title="Відкрити фото",
            filetypes=[("Зображення", "*.png *.jpg *.jpeg *.webp *.bmp *.tif *.tiff"), ("Усі файли", "*")])
        if not filename:
            return
        try:
            with Image.open(filename) as image:
                original = np.array(ImageOps.exif_transpose(image).convert("RGB"))
        except (OSError, ValueError, Image.DecompressionBombError) as exc:
            messagebox.showerror("Не вдалося відкрити фото", str(exc))
            return
        self.source = Path(filename).resolve()
        self.output = None
        self.original = original
        self.result = None
        self.rendered_settings = None
        self._draw()
        self._schedule()

    def _settings(self) -> tuple:
        return (*(round(v.get(), 1) for v in self.values), self.gray.get(), self.negative.get())

    def _schedule(self) -> None:
        if self.original is None:
            return
        self.generation += 1
        if self.pending is not None:
            self.root.after_cancel(self.pending)
        self.pending = self.root.after(250, self._submit)

    def _submit(self) -> None:
        self.pending = None
        if self.original is None:
            return
        if self.future is not None:
            self.future.cancel()
        self.last_settings = (self.generation, self._settings())
        self.future = self.pool.submit(_render, self.original, *self.last_settings[1])
        self.status.set("Обробка…")

    def _poll(self) -> None:
        if self.future is not None and self.future.done():
            future, self.future = self.future, None
            generation, settings = self.last_settings
            if generation == self.generation:
                try:
                    self.result = future.result()
                    self.rendered_settings = settings
                    self._draw()
                    if self.auto.get():
                        self._save_auto()
                    else:
                        self.status.set("Результат готовий. Для збереження натисніть «Зберегти як…».")
                except (OSError, ValueError, MemoryError) as exc:
                    self.status.set(f"Помилка обробки або збереження: {exc}")
        self.root.after(100, self._poll)

    def _draw(self) -> None:
        self.photos = []
        for canvas, array in zip(self.canvases, (self.original, self.result)):
            canvas.delete("all")
            width, height = max(canvas.winfo_width(), 1), max(canvas.winfo_height(), 1)
            if array is None:
                canvas.create_text(width / 2, height / 2, text="Фото не вибрано" if self.original is None
                                   else "Очікування результату", fill="#c9d1d9")
                continue
            image = Image.fromarray(array)
            image.thumbnail((width, height), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(image)
            self.photos.append(photo)
            canvas.create_image(width / 2, height / 2, image=photo, anchor="center")

    def _save_auto(self) -> None:
        if self.output is None:
            self.output = _save_new(self.result, self.source)
        else:
            _replace_png(self.result, self.output)
        self.status.set(f"Збережено: {self.output}")

    def _save_as(self) -> None:
        if self.result is None or self.rendered_settings != self._settings():
            messagebox.showinfo("Збереження", "Спочатку відкрийте фото та дочекайтеся обробки.")
            return
        filename = filedialog.asksaveasfilename(
            title="Зберегти результат", initialdir=str(self.source.parent),
            initialfile=self.source.stem + "_filtered.png", defaultextension=".png",
            filetypes=[("PNG", "*.png")])
        if not filename:
            return
        target = Path(filename).resolve()
        if target == self.source:
            messagebox.showerror("Збереження", "Оригінал не можна перезаписати.")
            return
        try:
            _replace_png(self.result, target)
            self.output = target
            self.status.set(f"Збережено: {target}")
        except OSError as exc:
            messagebox.showerror("Не вдалося зберегти", str(exc))

    def _reset(self) -> None:
        for i, value in enumerate((1.0, 1.0, 0.0)):
            self.values[i].set(value)
            self.numbers[i].set(f"{value:.1f}")
        self.gray.set(False)
        self.negative.set(False)
        self._schedule()

    def _close(self) -> None:
        self.pool.shutdown(wait=False, cancel_futures=True)
        self.root.destroy()


def main() -> None:
    """Launch the desktop editor.

    Examples:
        Run `python app.py` from the project root to open the editor.
    """
    root = tk.Tk()
    _Editor(root)
    root.mainloop()
