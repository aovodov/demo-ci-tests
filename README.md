# Demo CI Tests — Демо-проект автотестов для TestOps

Лёгкий демонстрационный набор автотестов на **Python + pytest + allure-pytest** для имитации интернет-магазина (`shop/`). Проект не требует внешних сервисов, БД или сети — все тесты выполняются локально в памяти и предназначены для демонстрации возможностей **Allure TestOps** при интеграции с CI/CD: структуры дерева тест-кейсов, кастомных полей, слоёв тестирования, владельцев, тегов, параметризации, вложенных шагов и предпросмотра различных типов вложений.

## Структура проекта

```text
.
├── pytest.ini                     # Конфигурация pytest (testpaths = tests, pythonpath = .)
├── requirements.txt               # Зависимости: pytest, allure-pytest
├── shop/                          # Мини-приложение интернет-магазина (тестируемая логика)
│   ├── catalog.py                 # Товары, поиск, фильтрация по цене, форматирование цены
│   ├── cart.py                    # Корзина и применение промокодов (WELCOME15)
│   ├── checkout.py                # Авторизация платежа по карте и генерация HTTP-трассировки
│   └── account.py                 # История заказов, экспорт CSV, HTML-чек, списание бонусов
└── tests/                         # Автотесты с аннотациями Allure (9 файлов, 10 тест-кейсов)
    ├── catalog/
    │   ├── test_search.py         # API-поиск по точному названию
    │   └── test_filters.py        # UI-фильтрация каталога по диапазону цен
    ├── money/
    │   └── test_format.py         # Unit-тест форматирования цены
    ├── cart/
    │   ├── test_cart.py           # UI-добавление товаров в корзину и подсчёт суммы
    │   └── test_promo.py          # API-применение промокода WELCOME15
    ├── checkout/
    │   └── test_payment.py        # E2E-оплата картой (параметризован: VISA, MIR)
    └── account/
        ├── test_export.py         # API-экспорт истории заказов в CSV
        ├── test_receipt.py        # UI-проверка электронного HTML-чека
        └── test_loyalty.py        # API-списание бонусных баллов (учитывает фича-флаг)
```

## Быстрый старт

Установка зависимостей и запуск тестов с генерацией результатов для Allure / Allure TestOps:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Запуск тестов с сохранением allure-results
pytest --alluredir=allure-results -v
```

Запуск выборочного подмножества (например, по слою или папке):

```bash
pytest tests/checkout/test_payment.py --alluredir=allure-results -v
```

После прогона каталог `allure-results/` готов к загрузке в Allure TestOps (например, через `allurectl upload allure-results`) или к просмотру локально (`allure serve allure-results`).

## Список тестов

Всего в репозитории **9 тестовых функций**, которые при прогоне дают **10 тест-кейсов** (за счёт параметризации оплаты картами `VISA` и `MIR`):

| Файл | Тест-кейс | Epic → Feature → Story | Suite | Layer | Owner | Severity | Теги | Вложения / особенности |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `tests/catalog/test_search.py` | Поиск товара по точному названию через API | Витрина → Каталог и поиск → Поиск товара | Каталог API | `api` | `anna.qa` | `CRITICAL` | `smoke`, `regress`, `api` | `JSON` (запрос/ответ), вложенные шаги, ссылка на спецификацию |
| `tests/catalog/test_filters.py` | Фильтрация каталога по диапазону цен 500–1500 ₽ | Витрина → Каталог и поиск → Фильтры каталога | Каталог UI | `ui` | `anna.qa` | `NORMAL` | `regress`, `ui` | `SVG` («скриншот» каталога), параметры `minPrice`/`maxPrice` |
| `tests/money/test_format.py` | Цена всегда форматируется ровно с двумя знаками после запятой | Витрина → Каталог и поиск → Вывод цены | Утилиты (Unit) | `unit` | `ivan.dev` | `CRITICAL` | `regress`, `unit` | Параметр `amount`, подробное сообщение `assert` |
| `tests/cart/test_cart.py` | Добавление товара в корзину и обновление счётчика | Покупка → Корзина → Добавление товаров | Корзина UI | `ui` | `maria.sdet` | `CRITICAL` | `smoke`, `ui` | `JSON` (состояние корзины) |
| `tests/cart/test_promo.py` | Применение промокода WELCOME15 снижает сумму заказа на 15% | Покупка → Корзина → Промокоды и скидки | Корзина API | `api` | `ivan.dev` | `CRITICAL` | `regress`, `api`, `payments` | `JSON` (ответ Promo API), параметры `promoCode`/`subtotal` |
| `tests/checkout/test_payment.py` | Оплата заказа банковской картой `[VISA]` / `[MIR]` | Покупка → Оформление и оплата → Оплата картой | Оплата E2E | `e2e` | `maria.sdet` | `BLOCKER` | `smoke`, `payments`, `e2e` | `@pytest.mark.parametrize`, `allure.dynamic.title`, `TEXT` (HTTP-трассировка / лог 504 при `TimeoutError`) |
| `tests/account/test_export.py` | Экспорт истории заказов в CSV включает заголовок и все строки | Личный кабинет → История заказов → Экспорт в CSV | Личный кабинет API | `api` | `anna.qa` | `NORMAL` | `regress`, `api` | `CSV` (выгрузка заказов) |
| `tests/account/test_receipt.py` | Электронный чек содержит список товаров и реквизиты продавца | Личный кабинет → История заказов → Электронный чек | Личный кабинет UI | `ui` | `maria.sdet` | `MINOR` | `regress`, `ui` | `HTML` (рендер электронного чека) |
| `tests/account/test_loyalty.py` | Списание бонусных баллов при оформлении заказа | Личный кабинет → Программа лояльности → Списание баллов | Личный кабинет API | `api` | `ivan.dev` | `NORMAL` | `regress`, `api` | Условный `pytest.skip` при `LOYALTY_SPEND_ENABLED = False` |

## Используемые аннотации и возможности Allure / TestOps

### 1. Иерархия и группировка (Деревья в TestOps)
- **`@allure.epic` / `@allure.feature` / `@allure.story`** — формируют BDD-дерево функциональности в Allure TestOps:
  - Эпики: `Витрина`, `Покупка`, `Личный кабинет`.
- **`@allure.suite`** — группирует тесты по тестовым наборам (сьютам): `Каталог API`, `Каталог UI`, `Утилиты (Unit)`, `Корзина UI`, `Корзина API`, `Оплата E2E`, `Личный кабинет API`, `Личный кабинет UI`.

### 2. Метаданные, кастомные поля и фильтрация
- **`@allure.label("owner", ...)`** — задаёт ответственного за тест-кейс (`anna.qa`, `maria.sdet`, `ivan.dev`). В Allure TestOps маппится на поле **Owner / Role** для распределения дефектов и ревью.
- **`@allure.label("layer", ...)`** — задаёт слой тестирования (`unit`, `api`, `ui`, `e2e`). В Allure TestOps используется в **Test Layers** и аналитике пирамиды тестирования.
- **`@allure.severity(...)`** — уровень критичности (`BLOCKER`, `CRITICAL`, `NORMAL`, `MINOR`).
- **`@allure.tag(...)`** — теги для фильтрации и формирования тестовых планов (`smoke`, `regress`, `payments`, `unit`, `api`, `ui`, `e2e`).
- **`@allure.title(...)`** и **`allure.dynamic.title(...)`** — человекочитаемое название тест-кейса (в `test_payment.py` формируется динамически с указанием платёжной системы `[VISA]` / `[MIR]`).
- **`@allure.description(...)`** — описание цели проверки (поддерживает Markdown).
- **`@allure.link(url, name=...)`** — внешняя ссылка в карточке тест-кейса (в `test_search.py` прикреплена ссылка на спецификацию Catalog API).

### 3. Параметры, шаги и вложения
- **`@pytest.mark.parametrize`** — разделяет тест `test_pay_order_by_card` на два независимых прогона (`VISA` и `MIR`).
- **`allure.dynamic.parameter(name, value)`** — записывает входные параметры прогона в отчёт (например, `query`, `minPrice`, `maxPrice`, `amount`, `promoCode`, `subtotal`, `cardType`), что позволяет сравнивать запуски в TestOps.
- **`with allure.step("..."):`** — структурирует сценарий в пошаговый протокол; в `test_search.py` показаны **вложенные шаги** (проверка HTTP-статуса и валидация JSON-схемы внутри шага отправки запроса).
- **`allure.attach(..., attachment_type=...)`** — демонстрирует встроенный просмотр разных форматов вложений в TestOps:
  - `JSON` — тела запросов/ответов API и снимок состояния корзины;
  - `SVG` — имитация скриншота интерфейса каталога;
  - `TEXT` — HTTP-трассировка платежа (и лог ошибки `504 Gateway Timeout` в ветке `except TimeoutError`);
  - `CSV` — таблица выгруженных заказов;
  - `HTML` — электронный чек, отображаемый как веб-страница.

### 4. Сценарии для демо в ветках и CI
Код приложения специально подготовлен для удобного моделирования разных статусов в прогонах Allure TestOps:
- **Skipped**: переключение флага `LOYALTY_SPEND_ENABLED = False` в `shop/account.py` переводит `test_spend_bonus_points` в статус `Skipped` с пояснением о выключенном фича-флаге.
- **Broken / Timeout**: выбрасывание `TimeoutError` из `authorize_payment` (например, для `card_type == "MIR"`) прикрепляет вложение `Таймаут шлюза МИР` и переводит прогон в `Broken`.
- **Failed (AssertionError)**: изменение логики расчёта скидки в `shop/cart.py` или форматирования цены в `shop/catalog.py` воспроизводит наглядные падения с понятными сообщениями об ошибке.
