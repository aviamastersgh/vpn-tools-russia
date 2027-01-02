<div align="center">

# Проверка VPN-подписки – какие серверы работают у вас

<sub>Программа на Python без установки библиотек: проверит сотни серверов за минуту и сохранит те, что отвечают.</sub>

<h3><a href="#-запуск">⚡ ПРОВЕРИТЬ ПОДПИСКУ</a></h3>
<h3><a href="docs/network-diagnostics.md">🔧 НЕ ОТКРЫВАЕТСЯ САЙТ? НАЙТИ ПРИЧИНУ</a></h3>
<h3><a href="https://aviamastersgh.github.io/vpn-free-russia/go/tools-readme/">🚀 НУЖЕН СТАБИЛЬНЫЙ VPN БЕЗ ПРОВЕРОК?</a></h3>

</div>

---

## ⚡ Запуск

**Windows PowerShell**

```powershell
curl.exe -O https://raw.githubusercontent.com/aviamastersgh/vpn-tools-russia/main/check.py
python check.py
```

**macOS и Linux**

```bash
curl -O https://raw.githubusercontent.com/aviamastersgh/vpn-tools-russia/main/check.py
python3 check.py
```

Появится список самых быстрых серверов и итог:

```text
    48 мс  reality   203.0.113.10:443  Германия
    61 мс  reality   203.0.113.25:443  Нидерланды

Итог: отвечает – 97, нет ответа – 120, порт закрыт – 47
```

Сохранить рабочие и добавить их в приложение:

```bash
python3 check.py --save rabochie.txt
```

---

## 📚 Инструкции

| Инструкция | Что узнаете |
|---|---|
| [Проверка подписки](docs/config-check.md) | Все параметры и как читать результат |
| [Один сервер вручную](docs/endpoint-check.md) | Порт, маска Reality, выводы |
| [Почему не открывается сайт](docs/network-diagnostics.md) | Пять команд от кабеля до блокировки |

---

## 🔍 Что показывает проверка

| Итог | Значение |
|---|---|
| Отвечает | Сервер включён и доступен из вашей сети |
| Нет ответа | Выключен или закрыт оператором |
| Порт закрыт | Сервер жив, VPN на нём выключен |
| Соединение оборвано | Сеть рвёт такие соединения |

---

## ❓ FAQ

**Как проверить, какие VPN-серверы работают у меня?** Скачайте [check.py](https://raw.githubusercontent.com/aviamastersgh/vpn-tools-russia/main/check.py) и запустите `python3 check.py`. Через минуту увидите список отвечающих серверов.

**Безопасна ли программа?** Она только открывает соединение с портом сервера и закрывает его. Ваш трафик через серверы не идёт. Код в одном файле, его можно прочитать.

**Почему сервер отвечает, а VPN не подключается?** Программа не входит на сервер. Ключ или UUID мог устареть. Проверьте Real delay в приложении.

**Нужно ли что-то устанавливать?** Только Python 3.9 или новее. Дополнительных библиотек нет.

**Работает ли на телефоне?** На Android – в приложении Termux: `pkg install python`, затем те же команды. На iPhone проще Real delay в самом VPN-приложении.

**Почему Hysteria2 не проверяется?** Он работает через UDP: сервер молчит, пока не узнает клиента. Такие серверы проверяйте в приложении.

---

<!-- network:start -->
## 🤝 Партнёры

Если оплатите по этой ссылке, проект получит процент. Цена для вас не меняется.

| Партнёр | Что предлагает |
|---|---|
| [Носок VPN](https://aviamastersgh.github.io/vpn-free-russia/go/tools-partner/) | Платный VPN в Telegram: до 10 устройств, трафик без ограничений, отдельные режимы для YouTube и мобильного интернета |

---

## 🔗 Другие наши проекты

| Проект | Что внутри |
|---|---|
| [Бесплатный VPN для России](https://github.com/aviamastersgh/vpn-free-russia) | Подписка с проверкой серверов каждые 2 часа и инструкции для любых устройств |
| [Прокси для Telegram](https://github.com/aviamastersgh/mtproto-free-russia) | MTProto с подключением в одно нажатие, обновление каждые 2 часа |
| [Бесплатные прокси HTTP и SOCKS5](https://github.com/aviamastersgh/free-proxy-russia) | Список с проверкой через HTTPS каждые 2 часа, по типам и странам |
| [Нейросети в России](https://github.com/aviamastersgh/free-ai-russia) | Чаты и API, которые работают без VPN, боты, промпты, модели на своём компьютере |
| [Бесплатные LLM API](https://github.com/aviamastersgh/awesome-free-llm-apis-ru) | Где дают бесплатный ключ: модели, лимиты, адреса и примеры кода |
| [n8n на русском](https://github.com/aviamastersgh/n8n-russia) | Готовые схемы автоматизации: Telegram, GigaChat, 1С, ВКонтакте, таблицы и ИИ-агенты |
| [VPN без лишних слов](https://github.com/aviamastersgh/vpn-articles) | Короткие разборы: почему VPN отваливается и что проверить |
| [VLESS и Reality](https://github.com/aviamastersgh/vless-russia) | Как устроена ссылка vless://, какие программы подходят, ошибки и свой сервер |
| [Конфиги по протоколам](https://github.com/aviamastersgh/vpn-configs-russia) | Отдельные файлы VLESS, Trojan, Shadowsocks, VMess и Hysteria2 |
| [VPN с нуля за 7 шагов](https://github.com/aviamastersgh/vpn-guides-russia) | Курс для новичка: от выбора программы до раздельного трафика |
| [Свой прокси для Telegram](https://github.com/aviamastersgh/telegram-proxy-russia) | MTProto и SOCKS5 на своём сервере через Docker |
<!-- network:end -->

---

## ⭐ Сохраните страницу

Пригодилось – поставьте звезду: так инструкцию легче найти другим.

<p align="center">
<a href="https://github.com/aviamastersgh/vpn-tools-russia"><strong>⭐ Поставить звезду</strong></a>
&nbsp; · &nbsp;
<a href="https://github.com/aviamastersgh/vpn-tools-russia/discussions"><strong>Задать вопрос</strong></a>
&nbsp; · &nbsp;
<a href="CONTRIBUTING.md"><strong>Как помочь</strong></a>
</p>

<p align="center"><sub>Ссылка на VPN партнёрская: проект получает процент, если вы оплатите.</sub></p>

<p align="center"><a href="LICENSE">MIT</a></p>
