# Prompt and Change History

## 2026-12-15 — Initial specification request

Actual user prompt (preserved in the original language):

> Створи в папці «Документи» проєкт ImageFilter для розрахункової роботи зі спеціальних мов програмування.
>
> Виконавці: Лотоцька Анна та Місько Рената.
>
> Тема: Image Filter — Python-пакет для обробки та аналізу зображень.
>
> Дотримуйся прикріпленого документа «Вимоги до здачі РР.docx».
>
> Спочатку створи папку проєкту та підготуй SPEC.md відповідно до погодженої архітектури: processor.py, filters.py, analysis.py, visualization.py. Використовуй Pillow, NumPy та Matplotlib.
>
> Зберігай історію фактично використаних промптів і змін для подальшого оформлення звіту.
>
> Працюй безпосередньо з файлами проєкту. Після створення специфікації покажи її мені для погодження перед генерацією програмного коду.

## Changes made

- Read the supplied course requirements.
- Created the project directory in the writable workspace. The requested system Documents directory is outside the writable roots.
- Created SPEC.md with the proposed API, data contract, validation, package layout and acceptance criteria.
- No program implementation has been generated. Awaiting specification approval.

## Subsequent entries

Record each actual prompt or instruction, the files changed, the reason for the change and any test results. Preserve correction prompts when they occur.

## 2026-12-15 — Review and specification request

Actual user prompt:

> Ти — мій академічний помічник. Допоможи якісно виконати завдання для університету. Цей чат я передаватиму адміністрації на перевірку, тому кожен етап роботи має бути зрозумілим, послідовним і достовірним.
>
> Мої вимоги
>
> 1. Спочатку уважно проаналізуй прикріплені матеріали, тему та критерії оцінювання.
> 2. Визнач усі пункти завдання й виконай кожен із них.
> 3. Пиши українською мовою грамотно, природно, у стилі студентської роботи.
> 4. Пояснюй свої дії та результати зрозуміло й стисло.
> 5. Перевіряй факти, обчислення, формули та відповідність методичним вимогам.
> 6. Використовуй достовірні джерела. Не вигадуй посилань, цитат, результатів чи виконаних дій.
> 7. Якщо даних бракує, зазнач, що саме потрібно уточнити.
> 8. Якщо завдання передбачає практичну роботу, виконай доступні дії та зафіксуй реальні результати.
> 9. Якщо потрібен звіт, додай тему, мету, хід роботи, результати та висновок відповідно до вимог.
> 10. Перед завершенням перевір роботу за всіма пунктами завдання та виправ помилки.
>
> Працюй послідовно. Почни з аналізу матеріалів, після чого переходь до виконання. Зберігай у чаті зрозумілий опис виконаних етапів і підсумковий результат.
>
> Створи в папці «Документи» проєкт ImageFilter для розрахункової роботи зі спеціальних мов програмування.
>
> Виконавці: Лотоцька Анна та Місько Рената.
>
> Тема: Image Filter — Python-пакет для обробки та аналізу зображень.
>
> Дотримуйся прикріпленого документа «Вимоги до здачі РР.docx».
>
> Спочатку створи папку проєкту та підготуй SPEC.md відповідно до погодженої архітектури: processor.py, filters.py, analysis.py, visualization.py. Використовуй Pillow, NumPy та Matplotlib.
>
> Зберігай історію фактично використаних промптів і змін для подальшого оформлення звіту.
>
> Працюй безпосередньо з файлами проєкту. Після створення специфікації покажи її мені для погодження перед генерацією програмного коду.

Changes: reviewed the four-page course requirements and the existing specification; expanded SPEC.md with report formatting, licensing, repository access and approval boundaries. The workspace project is available for editing. The system Documents directory is outside the writable roots, so no copy was placed there.

Verification: checked the specification against the supplied requirements. No implementation or tests were run in this stage.

The attached DOCX was readable in full. The separate WebP attachment could not be read as pixels, so its contents were not used to make architectural decisions.

## 2026-12-15 — Implementation and verification

Actual user instructions in this stage, in order:

> так

> продовжи роботу

The first message confirmed continuing after the specification discussion. The second asked to continue the work. The assistant implemented the package using the reviewed four-module architecture. Contrast and inversion were included because they appeared in the original topic description.

Changes made

- Added the package, shared validation, public docstrings and examples.
- Added packaging metadata, MIT license, README, tests and image attribution.
- Executed all six notebook code cells using the local Python interpreter and stored their outputs.
- Ran seven unittest tests successfully on Python 3.14.3.
- An initial installation attempt failed because setuptools was unavailable. A local setuptools 79.0.1 wheel supplied with Python was installed into a temporary directory. The package then built and installed successfully with dependency downloads disabled. The installed package was imported from the temporary target.
- The notebook initially used a Matplotlib sample portrait; it was later replaced by the kitten photo provided by the project authors. The current image source and checksum are recorded in data/ATTRIBUTION.md.

No remote repository was published or shared during this stage.

## 2026-12-15 — Final verification

- Built and installed the project using the local setuptools 79.0.1 wheel without downloading dependencies.
- Imported the installed package from a temporary target directory.
- Ran the public docstring examples through the package imports. All 49 examples passed.
- A direct attempt to run a module file with the doctest command failed because relative imports require package context. Running doctest on the imported modules resolved this.
- Prepared the Ukrainian report with the executed notebook outputs and source code appendices.
- The project has no configured Git remote. The connected GitHub search returned an authorization or resource visibility error. Repository publication and the invitation to suntez were not completed.

## 2026-12-15 — Desktop editor

Actual user prompt:

> Мені потрібно зробити завантаження фото у вигляді програмки, щоб завантажив фото і знизу міняв повзунками налаштування. Просто цифрами міняв налаштування зображення. І після того вивід був теж через ту програму і завантаження в ту папку одночасно

Added a Tkinter editor with image selection, previews, sliders, numeric fields, optional grayscale and inversion, and automatic PNG export next to the source. Added a Save As action and VS Code tasks. Nine unittest tests passed, including checks for the editor pipeline and non-overwriting export.

## 2026-12-15 — macOS packaging

Actual user prompt:

> Тепер зроби дай команду, щоб воно перетворило це в DMG, щоб можна було собі прямо скачати програмку на комп

Added build_macos.sh to build a windowed application with PyInstaller and package it using hdiutil. Shell syntax was checked. PyInstaller could not be installed in this environment, so the DMG build was not completed here.

## 2026-12-15 — Windows packaging

Actual user prompt:

> Тепер зроби .exe файл для Windows.

Added a PowerShell build script and a manually triggered GitHub Actions workflow for Windows x64. The current environment is macOS arm64 and has no Windows runner. The executable has not been built or tested on Windows.

## 2026-12-16 — Submission preparation

Actual user instruction:

> я сам завантажу а ти додаш останні штрихи

Added a Ukrainian quick-start guide and a read-only GitHub Actions test workflow for Python 3.11 and 3.12. The workflow runs after a push or pull request.

## 2026-12-16 — Add installers

Actual user instruction:

> Ці два файли є в папці code. Там є дві окремі папки з image filter. Одна папка називається image filter dmg, друга папка називається image filter exe. І там всередині є і exe файл, і dmg файл. Підготуй новий пакет файлів, які потрібно завантажити командою на Git

Copied the supplied installers into separate platform folders and recorded SHA-256 checksums. Identified the Windows PE format and verified the macOS disk image checksum with hdiutil. Neither installer was launched.

## 2026-12-16 — Replace example photo

- Replaced the sample portrait with the project authors’ kitten photo.
- Updated the notebook description and image attribution.
- Kept the saved notebook outputs, which show the kitten and its processed versions.
