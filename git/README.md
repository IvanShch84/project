# Конфигурационное управление
Инструмент командной строки для трансляции учебного конфигурационного языка
в формат JSON.
Парсер и транслятор реализованы с использованием библиотеки Lark.

## Возможности
Поддерживаются следующие конструкции языка:
- многострочные комментарии:
=begin
комментарий
=end
- вещественные числа (`\d*\.\d+`)
- строки:
"Это строка"
- массивы (в том числе вложенные):
list(1.0, 2.0, list(3.0))
- объявления констант:
var имя значение
- вычисление констант на этапе трансляции:
!{имя}
Результатом вычисления константного выражения является соответствующее значение.

## Структура проекта
project/
├── main.py
├── test_config_translator.py
├── examples/
│ ├── server.conf
│ └── physics.conf
└── output/
├── server.json
└── physics.json

## Установка зависимостей
```bash
pip install lark pytest
```
## Использование
python main.py --input <входной_файл> --output <выходной_файл>

## Пример
python main.py --input examples/physics.conf --output output/physics.json

## Примеры конфигураций
### Пример 1 — серверная конфигурация
examples/server.conf

=begin
Конфигурация сервера
=end

var timeout 5.5
var host "localhost"
var ports list(80.0, 443.0)
var default_timeout !{timeout}

### Результат:

{
  "timeout": 5.5,
  "host": "localhost",
  "ports": [80.0, 443.0],
  "default_timeout": 5.5
}

## Запуск тестов
pytest tests.py