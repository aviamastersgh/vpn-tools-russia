# Проверка VPN-подписки программой check.py

Программа показывает, какие серверы из подписки отвечают именно с вашего компьютера и вашего интернета. Нужен только Python 3.9 или новее, устанавливать библиотеки не надо.

## Запуск

**Windows.** Установите Python из Microsoft Store, откройте PowerShell:

```powershell
curl.exe -O https://raw.githubusercontent.com/aviamastersgh/vpn-tools-russia/main/check.py
python check.py
```

**macOS и Linux:**

```bash
curl -O https://raw.githubusercontent.com/aviamastersgh/vpn-tools-russia/main/check.py
python3 check.py
```

Без параметров проверяется список для России из проекта [vpn-free-russia](https://github.com/aviamastersgh/vpn-free-russia).

## Своя подписка

```bash
python3 check.py podpiska.txt --top 20 --save rabochie.txt
```

| Параметр | Что делает |
|---|---|
| `--top 20` | Показать 20 самых быстрых |
| `--save файл` | Сохранить ответившие серверы: файл можно импортировать в приложение |
| `--timeout 8` | Ждать дольше на медленном интернете |
| `--threads 10` | Проверять по 10 сразу, если роутер зависает |

## Как читать результат

```text
Серверов в списке: 264, проверяю 264…
    48 мс  reality   203.0.113.10:443  Германия
    61 мс  reality   203.0.113.25:443  Нидерланды

Итог: отвечает – 97, нет ответа – 120, порт закрыт – 47
```

«Отвечает» значит, что сервер включён и доступен из вашей сети. Войти на него программа не пытается, поэтому последнее слово за проверкой **Real delay** в приложении.

Не запускайте проверку при включённом VPN: получится время через него.

<p><a href="../README.md"><strong>← К содержанию</strong></a></p>
