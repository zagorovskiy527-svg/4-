# Установка проекта «Планеты»

Для работы нужен Python 3. Проверено на Python 3.14 под Windows. Все зависимости входят в стандартную библиотеку Python.

## 1. Проверьте Python

Откройте терминал и выполните команду.

```sh
python --version
```

Если команда не найдена, [установите Python](https://www.python.org/downloads/) и заново откройте терминал. В Windows вместо `python` можно использовать `py`, в Linux и macOS — `python3`.

## 2. Получите проект

Если установлен Git, выполните команды в папке, где хотите сохранить проект.

```sh
git clone https://github.com/zagorovskiy527-svg/4-.git
cd 4-
```

Без Git можно [скачать ZIP](https://github.com/zagorovskiy527-svg/4-/archive/refs/heads/main.zip). Распакуйте архив и откройте терминал в папке, где лежат `README.md` и каталог `planets`.

## 3. Проверьте установку

Этот пример читает первую запись из `input.txt` и выводит сведения о планете.

```sh
cd planets
python -c "from pathlib import Path; from parsers import parse_line; print(parse_line(Path('input.txt').read_text(encoding='utf-8').splitlines()[0]))"
cd ..
```

Ожидаемый результат

```text
Планета: Земля, дата открытия: 2024.01.15, радиус: 4.0, координаты: (10.0, 10.0)
```

## Консольное меню

Команда запуска из корня проекта

```sh
python planets/main.py
```

> **Известная ошибка.** В текущей версии меню не открывается. Файл `main.py` импортирует отсутствующую функцию `parse_file` из `parsers.py`. Если проверка выше прошла успешно, переустанавливать Python не нужно.

[Открыть справочник по модулям и функциям](https://zagorovskiy527-svg.github.io/4-/)
