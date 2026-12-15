#!/usr/bin/env python3
"""Собирает index.html (RU) и en.html из одной разметки. Запуск: python3 build.py"""
import json, pathlib

D = pathlib.Path(__file__).parent
B = 'https://enterno.io'

ICONS = {
 'chev': '<path d="m6 9 6 6 6-6"/>', 'search': '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
 'menu': '<path d="M4 6h16M4 12h16M4 18h16"/>', 'x': '<path d="M18 6 6 18M6 6l12 12"/>',
 'activity': '<path d="M22 12h-4l-3 8L9 4l-3 8H2"/>', 'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'sparkles': '<path d="M12 3l1.8 4.7L18.5 9.5 13.8 11.3 12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.7 1.8 1.8.7-1.8.7L19 20l-.7-1.8-1.8-.7 1.8-.7z"/>',
 'plug': '<path d="M9 2v6M15 2v6M6 8h12v3a6 6 0 0 1-12 0zM12 17v5"/>', 'code': '<path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/>',
 'cpu': '<rect x="5" y="5" width="14" height="14" rx="2"/><path d="M9 9h6v6H9zM9 1v4M15 1v4M9 19v4M15 19v4M1 9h4M1 15h4M19 9h4M19 15h4"/>',
 'badge': '<path d="M12 2l3 3h4v4l3 3-3 3v4h-4l-3 3-3-3H5v-4l-3-3 3-3V5h4z"/><path d="m9 12 2 2 4-4"/>',
 'book': '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5V21h16"/>',
 'file': '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/>',
 'alert': '<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0zM12 9v4M12 17h.01"/>',
 'help': '<circle cx="12" cy="12" r="9"/><path d="M9.1 9a3 3 0 0 1 5.8 1c0 2-3 3-3 3M12 17h.01"/>',
 'compass': '<circle cx="12" cy="12" r="9"/><path d="m16 8-2 6-6 2 2-6z"/>', 'chart': '<path d="M3 3v18h18M7 15l4-4 3 3 5-6"/>',
 'scale': '<path d="M12 3v18M5 7h14M5 7l-3 7a4 4 0 0 0 6 0zM19 7l-3 7a4 4 0 0 0 6 0z"/>',
 'history': '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5M12 7v5l4 2"/>', 'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
 'tool': '<path d="M14.7 6.3a4 4 0 0 0-5.4 5.4L3 18l3 3 6.3-6.3a4 4 0 0 0 5.4-5.4l-2.5 2.5-2.4-.6-.6-2.4z"/>',
 'play': '<path d="m6 4 14 8-14 8z"/>', 'layout': '<rect x="3" y="3" width="7" height="9" rx="1"/><rect x="14" y="3" width="7" height="5" rx="1"/><rect x="14" y="12" width="7" height="9" rx="1"/><rect x="3" y="16" width="7" height="5" rx="1"/>',
 'settings': '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 'logout': '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/>', 'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
 'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>', 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
}

T = {
 'ru': dict(
  lang='ru', other='en', home='/', title='enterno.io — концепт шапки сайта', skip='Перейти к содержимому',
  product='Продукт', tools='Инструменты', res='Ресурсы', pricing='Тарифы',
  search='Поиск по сайту', login='Войти', signup='Начать бесплатно', menu='Меню',
  navLabel='Основное меню', langLabel='Язык сайта',
  prodMon='Мониторинг', prodDev='Для разработчиков',
  products=[
   ('Мониторинг сайтов', 'Доступность, SSL, домен и время ответа', '/monitoring', 'activity'),
   ('Cron и фоновые задачи', 'Heartbeat: узнайте, если задача не отработала', '/heartbeat', 'clock'),
   ('AI-видимость', 'Как сайт видят AI-ассистенты', '/ai-visibility', 'sparkles'),
   ('Значок «Проверено»', 'Покажите посетителям, что сайт под наблюдением', '/verified', 'badge'),
  ],
  devs=[
   ('Интеграции и оповещения', 'Telegram, почта, вебхуки', '/integrations', 'plug'),
   ('API', 'Все проверки и мониторы через REST', '/api-docs', 'code'),
   ('MCP-сервер', 'Проверки прямо из Claude Desktop', '/mcp-server', 'cpu'),
   ('IP-адреса мониторинга', 'Для белого списка файрвола', '/monitoring-ips', 'shield'),
  ],
  cardH='Разведчик — бесплатно навсегда', cardP='10 мониторов, проверка раз в 5 минут, оповещения в Telegram и на почту.',
  cardBtn='Начать бесплатно', cardNote='Карта не нужна',
  toolsFoot='Ищете что-то конкретное? Нажмите <kbd>/</kbd> или <kbd>Ctrl</kbd> <kbd>K</kbd>', toolsAll='Все инструменты',
  resLearn='Изучить', resHelp='Помощь', resNews='Новости',
  learn=[('Статьи', 'Разборы и практические советы', '/articles', 'book'), ('How-to гайды', 'Пошаговые инструкции', '/how-to', 'compass'),
         ('Глоссарий', 'Термины простым языком', '/glossary', 'file'), ('Исследования', 'Данные по тысячам сайтов', '/research', 'chart')],
  help_=[('Справка', 'Ответы на частые вопросы', '/help', 'help'), ('Документация API', 'Методы, примеры, лимиты', '/api-docs', 'code'),
         ('Контакты', 'Напишите нам', '/contact', 'mail')],
  news=[('Сбои сервисов', 'Что сейчас не работает в интернете', '/outages', 'alert'), ('Что нового', 'История обновлений', '/changelog', 'history'),
        ('Сравнения', 'enterno.io и другие сервисы', '/compare', 'scale')],
  resRef='Справочники',
  refs=[('HTTP-заголовки', 'Что значит каждый заголовок', '/headers', 'file'), ('HTTP-коды', 'Все коды ответа сервера', '/status-codes', 'file'),
        ('SSL-ошибки', 'Причины и как исправить', '/ssl-errors', 'shield'), ('TCP/UDP-порты', 'Какой сервис на каком порту', '/ports', 'globe')],
  acctDash='Дашборд', acctMon='Мониторы', acctSet='Настройки', acctOut='Выйти', acctLabel='Меню аккаунта',
  acctName='Анна', acctPlan='Разведчик', meter='3/10', meterTitle='Мониторы: 3 из 10',
  dHello='Анна', dPlan='Разведчик · 3 из 10 мониторов',
  cmdLabel='Поиск по сайту', cmdPh='Инструмент, страница или адрес сайта', cmdNav='выбрать', cmdOpen='открыть', cmdClose='закрыть',
  langRow='Язык',
  demoH='Шапка enterno.io: концепт', demoLead='Весь сайт в трех меню, поиск по страницам и инструментам, вход и регистрация на виду. Попробуйте: нажмите «/» или откройте меню.',
  guest='Гость', member='Вошел в аккаунт',
  cards=[
   ('Весь сайт, а не только инструменты', ['«Продукт» — мониторинг и платные возможности: раньше их не было в шапке.', '«Инструменты» — 77 проверок по категориям, без обрезанных описаний и прокрутки внутри меню.', '«Ресурсы» — статьи, справка, документация, сбои сервисов, история обновлений.']),
   ('Поиск находит всё', ['Поле поиска видно сразу, открывается по «/» и Ctrl K.', 'Ищет инструменты, страницы и разделы, понимает «е» и «ё».', 'Если ввести адрес сайта — сразу предложит проверить его.']),
   ('Вход и регистрация на виду', ['Рядом две кнопки: «Войти» и «Начать бесплатно».', 'На телефоне обе кнопки — первыми в меню, а не внизу списка.', 'После входа — аватар, тариф, счетчик мониторов и меню аккаунта.']),
   ('Язык — понятный переключатель', ['RU и EN рядом, текущий язык выделен.', 'Переключение ведет на ту же страницу на другом языке.', 'На телефоне — отдельной строкой внизу меню.']),
  ],
  note='Прототип для согласования: ссылки ведут на настоящие страницы enterno.io, вход в аккаунт имитируется. Данные инструментов сняты с сайта 15.12.2026.',
  i18n=dict(grpAct='Быстрые действия', grpPop='Популярное', grpTools='Инструменты', grpCheck='Проверить сайт',
   chkHealth='Проверить %s в Health Score', none='По запросу «%s» ничего не нашлось. Откройте <a href="https://enterno.io/tools">все инструменты</a> или <a href="https://enterno.io/help">справку</a>.',
   menuOpen='Открыть меню', menuClose='Закрыть меню',
   actions=[['Создать аккаунт бесплатно', B + '/register', 'user', ''], ['Войти', B + '/login', 'user', ''], ['Тарифы', B + '/pricing', 'file', '']],
   popular=['SSL', 'DNS', 'Health Score', 'PageSpeed', 'WHOIS', 'Ping']),
 ),
 'en': dict(
  lang='en', other='ru', home='/en/', title='enterno.io — header concept', skip='Skip to content',
  product='Product', tools='Tools', res='Resources', pricing='Pricing',
  search='Search the site', login='Sign in', signup='Start free', menu='Menu',
  navLabel='Main menu', langLabel='Site language',
  prodMon='Monitoring', prodDev='For developers',
  products=[
   ('Website monitoring', 'Uptime, SSL, domain and response time', '/monitoring', 'activity'),
   ('Cron & background jobs', 'Heartbeat: know when a job did not run', '/heartbeat', 'clock'),
   ('AI visibility', 'How AI assistants see your site', '/ai-visibility', 'sparkles'),
   ('“Verified” badge', 'Show visitors the site is monitored', '/verified', 'badge'),
  ],
  devs=[
   ('Integrations & alerts', 'Telegram, email, webhooks', '/integrations', 'plug'),
   ('API', 'Every check and monitor over REST', '/api-docs', 'code'),
   ('MCP server', 'Run checks from Claude Desktop', '/mcp-server', 'cpu'),
   ('Monitoring IP addresses', 'For your firewall allowlist', '/monitoring-ips', 'shield'),
  ],
  cardH='Scout — free forever', cardP='10 monitors, checks every 5 minutes, alerts to Telegram and email.',
  cardBtn='Start free', cardNote='No card required',
  toolsFoot='Looking for something specific? Press <kbd>/</kbd> or <kbd>Ctrl</kbd> <kbd>K</kbd>', toolsAll='All tools',
  resLearn='Learn', resHelp='Help', resNews='News',
  learn=[('Articles', 'Deep dives and practical tips', '/articles', 'book'), ('How-to guides', 'Step-by-step instructions', '/how-to', 'compass'),
         ('Glossary', 'Terms in plain words', '/glossary', 'file'), ('Research', 'Data from thousands of sites', '/research', 'chart')],
  help_=[('Help center', 'Answers to common questions', '/help', 'help'), ('API docs', 'Methods, examples, limits', '/api-docs', 'code'),
         ('Contact', 'Write to us', '/contact', 'mail')],
  news=[('Outages', 'What is down on the internet right now', '/outages', 'alert'), ('What’s new', 'Release history', '/changelog', 'history'),
        ('Comparisons', 'enterno.io vs other services', '/compare', 'scale')],
  resRef='References',
  refs=[('HTTP headers', 'What every header means', '/headers', 'file'), ('HTTP status codes', 'Every server response code', '/status-codes', 'file'),
        ('SSL errors', 'Causes and fixes', '/ssl-errors', 'shield'), ('TCP/UDP ports', 'Which service runs on which port', '/ports', 'globe')],
  acctDash='Dashboard', acctMon='Monitors', acctSet='Settings', acctOut='Sign out', acctLabel='Account menu',
  acctName='Anna', acctPlan='Scout', meter='3/10', meterTitle='Monitors: 3 of 10',
  dHello='Anna', dPlan='Scout · 3 of 10 monitors',
  cmdLabel='Search the site', cmdPh='Tool, page or website address', cmdNav='select', cmdOpen='open', cmdClose='close',
  langRow='Language',
  demoH='enterno.io header: concept', demoLead='The whole site in three menus, search across pages and tools, sign in and sign up always visible. Try it: press “/” or open a menu.',
  guest='Guest', member='Signed in',
  cards=[
   ('The whole site, not just tools', ['“Product” — monitoring and paid features, missing from the header until now.', '“Tools” — 77 checks by category, no truncated descriptions or scrolling inside the menu.', '“Resources” — articles, help, docs, outages, release history.']),
   ('Search finds everything', ['The search field is visible and opens with “/” and Ctrl K.', 'It finds tools, pages and sections.', 'Type a website address and it offers to check it.']),
   ('Sign in and sign up in plain sight', ['Two buttons side by side: “Sign in” and “Start free”.', 'On phones both come first in the menu, not at the bottom.', 'Signed in: avatar, plan, monitor meter and an account menu.']),
   ('A clear language switch', ['RU and EN side by side, the current one highlighted.', 'Switching keeps you on the same page.', 'On phones it has its own row at the bottom of the menu.']),
  ],
  note='Prototype for review: links go to real enterno.io pages, signing in is simulated. Tool data taken from the live site on 15.12.2026.',
  i18n=dict(grpAct='Quick actions', grpPop='Popular', grpTools='Tools', grpCheck='Check a site',
   chkHealth='Check %s with Health Score', none='Nothing found for “%s”. Open <a href="https://enterno.io/en/tools">all tools</a> or the <a href="https://enterno.io/en/help">help center</a>.',
   menuOpen='Open menu', menuClose='Close menu',
   actions=[['Create a free account', B + '/en/register', 'user', ''], ['Sign in', B + '/en/login', 'user', ''], ['Pricing', B + '/en/pricing', 'file', '']],
   popular=['SSL', 'DNS', 'Health Score', 'PageSpeed', 'WHOIS', 'Ping']),
 ),
}

def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"></use></svg>'

def url(lang, path):
    return B + (path if lang == 'ru' else ('/en' + path if path != '/' else '/en/'))

def items(lang, rows, group):
    return ''.join(
        f'<a class="p-item" href="{url(lang, h)}" data-idx="{group}" data-icon="{i}" data-hint="{group}">{ico(i)}<span><b>{t}</b><small>{d}</small></span></a>'
        for t, d, h, i in rows)

def ditems(lang, rows):
    return ''.join(f'<li><a href="{url(lang, h)}">{ico(i)}{t}</a></li>' for t, d, h, i in rows)

def build(lang):
    s = T[lang]
    other_href = 'en.html' if lang == 'ru' else 'index.html'
    ru_href, en_href = ('index.html', 'en.html')
    sprite = '<svg width="0" height="0" class="sr-only" aria-hidden="true"><defs>' + ''.join(
        f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items()) + '</defs></svg>'
    langsw = (f'<div class="lang" role="group" aria-label="{s["langLabel"]}">'
              f'<a href="{ru_href}" hreflang="ru" lang="ru" aria-current="{str(lang=="ru").lower()}">RU</a>'
              f'<a href="{en_href}" hreflang="en" lang="en" aria-current="{str(lang=="en").lower()}">EN</a></div>')
    cards = ''.join(f'<section class="card"><h2>{h}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in li) + '</ul></section>' for h, li in s['cards'])
    html = f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{s["title"]}</title>
<link rel="icon" href="logo.svg">
<link rel="stylesheet" href="header.css">
</head>
<body data-auth="out">
{sprite}
<a class="skip" href="#main">{s["skip"]}</a>
<header class="hdr">
  <div class="hdr__in">
    <a class="logo" href="{url(lang, "/")}"><img src="logo.svg" alt="" width="32" height="32"><span>enterno<span>.io</span></span></a>
    <nav class="nav" aria-label="{s["navLabel"]}">
      <button type="button" class="nav__btn" aria-expanded="false" aria-controls="p-product">{s["product"]}{ico("chev", "ico ico--sm chev")}</button>
      <button type="button" class="nav__btn" aria-expanded="false" aria-controls="p-tools">{s["tools"]}{ico("chev", "ico ico--sm chev")}</button>
      <button type="button" class="nav__btn" aria-expanded="false" aria-controls="p-res">{s["res"]}{ico("chev", "ico ico--sm chev")}</button>
      <a class="nav__link" href="{url(lang, "/pricing")}" data-idx="{s["product"]}" data-icon="file">{s["pricing"]}</a>
    </nav>
    <div class="act">
      <button type="button" class="search-trigger" data-cmd-open aria-label="{s["search"]} (Ctrl K)">{ico("search")}<span>{s["search"]}</span><kbd>/</kbd></button>
      {langsw}
      <a class="btn btn--ghost guest" href="{url(lang, "/login")}">{s["login"]}</a>
      <a class="btn btn--primary guest" href="{url(lang, "/register")}">{s["signup"]}</a>
      <a class="meter member" href="{url(lang, "/monitors")}" title="{s["meterTitle"]}" aria-label="{s["meterTitle"]}">{s["meter"]}</a>
      <div class="acct member">
        <button type="button" class="acct__btn" aria-expanded="false" aria-controls="acct-menu"><span class="avatar" aria-hidden="true">{s["acctName"][0]}</span><span class="plan">{s["acctPlan"]}</span><span class="sr-only">{s["acctLabel"]}</span></button>
        <div class="panel panel--acct" id="acct-menu" hidden>
          <a class="p-item" href="{url(lang, "/dashboard")}">{ico("layout")}<span><b>{s["acctDash"]}</b></span></a>
          <a class="p-item" href="{url(lang, "/monitors")}">{ico("activity")}<span><b>{s["acctMon"]}</b></span></a>
          <a class="p-item" href="{url(lang, "/settings")}">{ico("settings")}<span><b>{s["acctSet"]}</b></span></a>
          <a class="p-item" href="{url(lang, "/logout")}">{ico("logout")}<span><b>{s["acctOut"]}</b></span></a>
        </div>
      </div>
      <button type="button" class="icon-btn only-m" data-cmd-open aria-label="{s["search"]}">{ico("search")}</button>
      <button type="button" class="icon-btn only-m" id="burger" aria-expanded="false" aria-controls="drawer" aria-label="{s["i18n"]["menuOpen"]}"><svg class="ico" aria-hidden="true"><use href="#i-menu"></use></svg></button>
    </div>
  </div>

  <div class="panel panel--product" id="p-product" hidden>
    <div class="panel__in">
      <div><p class="p-title">{s["prodMon"]}</p>{items(lang, s["products"], s["product"])}</div>
      <div><p class="p-title">{s["prodDev"]}</p>{items(lang, s["devs"], s["product"])}</div>
      <aside class="p-card guest"><h3>{s["cardH"]}</h3><p>{s["cardP"]}</p><a class="btn btn--primary" href="{url(lang, "/register")}">{s["cardBtn"]}</a><span class="p-card__note">{s["cardNote"]}</span></aside>
      <aside class="p-card member"><h3>{s["acctPlan"]} · {s["meter"]}</h3><p>{s["cardP"]}</p><a class="btn btn--primary" href="{url(lang, "/dashboard")}">{s["acctDash"]}</a></aside>
    </div>
  </div>
  <div class="panel panel--tools" id="p-tools" hidden>
    <div class="panel__in">
      <div class="cats" role="tablist" aria-orientation="vertical" aria-label="{s["tools"]}"></div>
      <div class="tlist" id="tlist" role="tabpanel"></div>
      <div class="tools-foot"><span>{s["toolsFoot"]}</span><a href="{url(lang, "/tools")}">{s["toolsAll"]}: <span data-tools-total></span></a></div>
    </div>
  </div>
  <div class="panel panel--res" id="p-res" hidden>
    <div class="panel__in">
      <div><p class="p-title">{s["resLearn"]}</p>{items(lang, s["learn"], s["res"])}</div>
      <div><p class="p-title">{s["resHelp"]}</p>{items(lang, s["help_"], s["res"])}</div>
      <div><p class="p-title">{s["resNews"]}</p>{items(lang, s["news"], s["res"])}</div>
      <div><p class="p-title">{s["resRef"]}</p>{items(lang, s["refs"], s["res"])}</div>
    </div>
  </div>
</header>

<div class="drawer" id="drawer" hidden>
  <div class="d-acct guest">
    <a class="btn btn--primary btn--block" href="{url(lang, "/register")}">{s["signup"]}</a>
    <a class="btn btn--ghost btn--block" href="{url(lang, "/login")}">{s["login"]}</a>
  </div>
  <div class="d-acct member">
    <a class="d-member" href="{url(lang, "/dashboard")}"><span class="avatar" aria-hidden="true">{s["acctName"][0]}</span><div><b>{s["dHello"]}</b><span class="plan">{s["dPlan"]}</span></div>{ico("chev", "ico ico--sm")}</a>
  </div>
  <button type="button" class="d-search" data-cmd-open>{ico("search")}{s["search"]}</button>
  <div class="d-sec"><button type="button" aria-expanded="false" aria-controls="d-product">{s["product"]}{ico("chev", "ico chev")}</button>
    <ul id="d-product" hidden><li class="d-sub">{s["prodMon"]}</li>{ditems(lang, s["products"])}<li class="d-sub">{s["prodDev"]}</li>{ditems(lang, s["devs"])}</ul></div>
  <div class="d-sec"><button type="button" aria-expanded="false" aria-controls="d-tools">{s["tools"]}{ico("chev", "ico chev")}</button>
    <ul id="d-tools" hidden><li><a href="{url(lang, "/tools")}">{ico("layout")}{s["toolsAll"]}</a></li></ul></div>
  <div class="d-sec"><button type="button" aria-expanded="false" aria-controls="d-res">{s["res"]}{ico("chev", "ico chev")}</button>
    <ul id="d-res" hidden>{ditems(lang, s["learn"] + s["help_"] + s["news"] + s["refs"])}</ul></div>
  <a class="d-link" href="{url(lang, "/pricing")}">{s["pricing"]}</a>
  <div class="d-acct member"><a class="d-link" href="{url(lang, "/logout")}">{s["acctOut"]}</a></div>
  <div class="d-lang"><span>{s["langRow"]}</span>{langsw}</div>
</div>

<div class="cmd" id="cmd" hidden role="dialog" aria-modal="true" aria-label="{s["cmdLabel"]}">
  <div class="cmd__box">
    <div class="cmd__top">{ico("search")}<input id="cmd-input" type="text" role="combobox" aria-expanded="true" aria-controls="cmd-list" aria-autocomplete="list" autocomplete="off" spellcheck="false" placeholder="{s["cmdPh"]}" aria-label="{s["cmdLabel"]}"><kbd>Esc</kbd></div>
    <div class="cmd__list" id="cmd-list" role="listbox" aria-label="{s["cmdLabel"]}"></div>
    <div class="cmd__foot"><span><kbd>↑</kbd><kbd>↓</kbd> {s["cmdNav"]}</span><span><kbd>Enter</kbd> {s["cmdOpen"]}</span><span><kbd>Esc</kbd> {s["cmdClose"]}</span></div>
  </div>
</div>

<main id="main">
  <h1 class="demo-h">{s["demoH"]}</h1>
  <p class="demo-lead">{s["demoLead"]}</p>
  <div class="demo-ctl" role="group" aria-label="{s["guest"]} / {s["member"]}">
    <button type="button" class="chip" data-set-auth="out" aria-pressed="true">{ico("user")}{s["guest"]}</button>
    <button type="button" class="chip" data-set-auth="in" aria-pressed="false">{ico("layout")}{s["member"]}</button>
  </div>
  <div class="grid">{cards}</div>
  <p class="note">{s["note"]}</p>
</main>
<script>window.ENT_I18N = {{ "{lang}": {json.dumps(s["i18n"], ensure_ascii=False)} }};</script>
<script src="tools-data.js"></script>
<script src="header.js"></script>
</body>
</html>
'''
    return html

for lang, name in (('ru', 'index.html'), ('en', 'en.html')):
    (D / name).write_text(build(lang), encoding='utf-8')
    print('собран', name)
