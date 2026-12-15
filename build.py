#!/usr/bin/env python3
"""Собирает index.html (RU) и en.html из одной разметки. Запуск: python3 build.py

Иконки — из спрайта enterno.io (те же символы Lucide, что на сайте) плюс несколько недостающих.
Разделы кабинета — по templates/dashboard-hub.php, тарифы и лимиты — по enterno.io/pricing (15.12.2026).
"""
import json, pathlib

D = pathlib.Path(__file__).parent
B = 'https://enterno.io'
SPRITE = json.loads((D / 'icons.json').read_text(encoding='utf-8'))
EXTRA = {
 'chev': '<path d="m6 9 6 6 6-6"/>', 'menu': '<path d="M4 6h16M4 12h16M4 18h16"/>',
 'plus': '<path d="M5 12h14M12 5v14"/>', 'arrow-right': '<path d="M5 12h14M13 5l7 7-7 7"/>',
 'radar': '<path d="M19.07 4.93A10 10 0 0 0 6.99 3.34"/><path d="M2.29 9.62A10 10 0 1 0 21.31 8.35"/><path d="M16.24 7.76A6 6 0 1 0 8.23 16.67"/><path d="M17.99 11.66A6 6 0 0 1 15.77 16.67"/><circle cx="12" cy="12" r="2"/><path d="m13.41 10.59 5.66-5.66"/>',
 'compass': '<circle cx="12" cy="12" r="9"/><path d="m16 8-2 6-6 2 2-6z"/>',
 'scale': '<path d="M12 3v18M5 7h14M5 7l-3 7a4 4 0 0 0 6 0zM19 7l-3 7a4 4 0 0 0 6 0z"/>',
 'history': '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5M12 7v5l4 2"/>',
}

T = {
 'ru': dict(
  lang='ru', title='enterno.io — концепт шапки сайта, версия 2', skip='Перейти к содержимому',
  product='Продукт', tools='Инструменты', res='Ресурсы', pricing='Тарифы',
  search='Поиск по сайту', login='Войти', signup='Начать бесплатно', menu='Меню',
  navLabel='Основное меню', langLabel='Язык сайта',
  prod=[
   ('Следить за сайтом', [
    ('Мониторинг сайтов', 'HTTP, SSL, ping и DNS 24/7, оповещения за секунды', '/monitoring', 'activity'),
    ('Cron и фоновые задачи', 'Сигнал, если задача не отработала вовремя', '/heartbeat', 'heart-pulse'),
    ('Статус-страницы', 'Публичная страница доступности для клиентов', '/pricing#status-pages', 'monitor-check'),
    ('Производительность', 'Графики времени отклика ваших мониторов', '/performance', 'trending-up'),
   ]),
   ('Расти в поиске', [
    ('AI-видимость', 'Рекомендует ли ChatGPT, Perplexity и YandexGPT ваш бизнес', '/ai-visibility', 'sparkles'),
    ('Контроль SEO-регрессий', 'Узнайте, если релиз сломал страницы с трафиком', '/seo-guard', 'search'),
    ('Радар конкурентов', 'Изменения цен и лендингов конкурентов в тот же день', '/radar', 'radar'),
    ('Проверено Enterno', 'Домены, которые проходят все обязательные проверки', '/verified', 'shield-check'),
   ]),
   ('Разработчикам', [
    ('API', 'Все проверки и мониторы через REST', '/api-docs', 'braces'),
    ('MCP-сервер', 'Проверки прямо из AI-ассистента', '/mcp-server', 'cpu'),
    ('Интеграции и оповещения', 'Telegram, Slack, Discord, почта, вебхуки', '/integrations', 'plug'),
    ('Массовая проверка', 'До 20 сайтов за раз, экспорт в CSV и JSON', '/batch', 'list'),
    ('IP-адреса мониторинга', 'Для белого списка файрвола', '/monitoring-ips', 'shield'),
   ]),
  ],
  cardH='Бесплатный тариф «Разведчик»', cardL=['10 мониторов', 'Проверка раз в 5 минут', 'Оповещения в Telegram и на почту', '69 инструментов без ограничений'],
  cardBtn='Начать бесплатно', cardNote='Карта не нужна',
  popular='Популярное', toolsAllIn='Все в разделе', toolsFoot='Ищете конкретную проверку? Нажмите <kbd>/</kbd> или <kbd>Ctrl</kbd> <kbd>K</kbd>', toolsAll='Все инструменты',
  res_=[
   ('Изучить', [('Статьи', 'Разборы и практические советы', '/articles', 'book-open'), ('How-to гайды', 'Пошаговые инструкции', '/how-to', 'compass'),
                ('Глоссарий', 'Термины простым языком', '/glossary', 'file-text'), ('Исследования', 'Данные по тысячам сайтов', '/research', 'bar-chart-2')]),
   ('Справочники', [('HTTP-заголовки', 'Что значит каждый заголовок', '/headers', 'file-code'), ('HTTP-коды', 'Все коды ответа сервера', '/status-codes', 'list'),
                    ('SSL-ошибки', 'Причины и как исправить', '/ssl-errors', 'shield-x'), ('TCP/UDP-порты', 'Какой сервис на каком порту', '/ports', 'signal')]),
   ('Помощь и новости', [('Справка', 'Ответы на частые вопросы', '/help', 'circle-help'), ('Что нового', 'История обновлений', '/changelog', 'history'),
                         ('Сбои сервисов', 'Что сейчас не работает в интернете', '/outages', 'alert-triangle'), ('Сравнения', 'enterno.io и другие сервисы', '/compare', 'scale')]),
   ('Компания', [('О Enterno.io', 'Кто мы и что делаем', '/about', 'building-2'), ('Партнерская программа', '30% с оплат клиентов 12 месяцев', '/partners', 'rocket'),
                 ('Реферальная программа', '+30 дней Pro за каждого друга', '/referral', 'gift'), ('Контакты', 'Напишите нам', '/contact', 'mail')]),
  ],
  # вошедший пользователь (данные демо)
  uName='Анна', uMail='anna@example.ru', planName='Разведчик', planKind='бесплатный тариф',
  btnPlan='Тариф «Разведчик»', acctLabel='Кабинет и тариф',
  usage='Мониторы', usageOf='из', usageAria='Мониторы: занято 3 из 10 по тарифу «Разведчик». Открыть мониторы',
  cab='Кабинет', cabOpen='Открыть кабинет', addMon='Добавить монитор',
  planCardH='Ваш тариф', limits=[('Мониторы', '3 из 10', 30), ('Интервал проверки', 'раз в 5 минут', None), ('История', '14 дней', None), ('Регионы проверки', '1', None)],
  cmpPlans='Сравнить тарифы', managePlan='Тариф и оплата', upgrade='Повысить тариф', inclH='Входит в тариф',
  incl=['Проверка раз в 5 минут', 'История 14 дней', '1 регион проверки', 'Массовая проверка до 10 адресов', 'Оповещения в Telegram и на почту', '69 инструментов без ограничений'],
  nextShort='«Следопыт» за 299 ₽/мес: 30 мониторов, проверка раз в 3 минуты, история 30 дней',
  statusOk='3 монитора работают, открытых инцидентов нет',
  st=dict(
   usage={'free-low': ('3 из 10', 30), 'free-high': ('9 из 10', 90), 'paid-low': ('42 из 150', 28), 'paid-high': ('141 из 150', 94)},
   aria='Мониторы: занято %s по тарифу «%p». Открыть мониторы', left={'free': 'Остался 1 монитор', 'paid': 'Осталось 9 мониторов'},
   plan={'free': 'Разведчик', 'paid': 'Штурман'}, btnPlan={'free': 'Тариф «Разведчик»', 'paid': 'Тариф «Штурман»'}),
  upShort='Повысить', upAria='Повысить тариф: мониторы почти закончились',
  paidKind='платный тариф', paidIncl=['Проверка раз в минуту', 'История 90 дней', '12 регионов проверки', 'Массовая проверка до 50 адресов', 'RUM: Web Vitals посетителей', 'Команда до 5 человек, еженедельные отчеты'],
  payNext='Следующий платеж', payWhen='1 490 ₽, 15 января 2027', payCard='Продление автоматически, карта •• 4242',
  statusInc='Не отвечает shop-romashka.ru уже 12 минут', incSr='есть открытый инцидент',
  teamH='Рабочее пространство', teams=[('Личное', 'Только вы'), ('Ромашка, интернет-магазин', '5 участников'), ('Агентство «Север»', '3 участника')],
  langNames=[('ru', 'Русский'), ('en', 'English')],
  stateH='Состояние аккаунта', stateL=[('usage', 'Лимит почти исчерпан'), ('inc', 'Открытый инцидент'), ('plan', 'Платный тариф'), ('teams', 'Несколько команд')],
  needPlan='с тарифа «Штурман»',
  cabGroups=[
   ('Наблюдение', [('Мониторы', 'Доступность, SSL, DNS, ping', '/monitors', 'activity'), ('Инциденты', 'Что падало и сколько длилось', '/incidents', 'alert-triangle'),
                   ('Cron-задачи', 'Сигнал, если задача молчит', '/heartbeat', 'heart-pulse'), ('Синтетические проверки', 'Запросы и сценарии в браузере по расписанию', '/synthetics', 'list-checks'),
                   ('Реестр активов', 'Домены и сертификаты, сроки истечения', '/registry', 'calendar'), ('Производительность', 'Время отклика мониторов', '/performance', 'trending-up')]),
   ('Данные', [('Мои домены', 'Все домены под наблюдением', '/domains', 'globe'), ('История проверок', 'Ваши запуски инструментов', '/history', 'clock'),
               ('AI-видимость', 'Проекты и упущенные запросы', '/ai-visibility/projects', 'sparkles'), ('Контроль SEO-регрессий', 'Страницы, которые сломал релиз', '/seo-guard', 'search'),
               ('Радар конкурентов', 'Изменения цен и лендингов', '/radar', 'radar'), ('RUM', 'Web Vitals реальных посетителей', '/rum', 'gauge', 'pro'),
               ('SLA-отчеты', 'Доступность за прошлый месяц', '/sla-report', 'file-text')]),
   ('Подключения', [('Статус-страница', 'Публичная страница для клиентов', '/status-settings', 'monitor-check'), ('Интеграции', 'Telegram, Slack, Discord, почта', '/integrations', 'puzzle'),
                    ('API-ключи', 'Доступ к REST API', '/integrations', 'braces'), ('Вебхуки и логи', 'Журнал отправленных оповещений', '/monitor-logs', 'send'),
                    ('IP-адреса мониторинга', 'Для белого списка файрвола', '/monitoring-ips', 'shield')]),
   ('Аккаунт', [('Профиль и настройки', 'Имя, почта, пароль, уведомления', '/settings', 'settings'), ('Команда', 'Пригласите коллег', '/team', 'users'),
                ('Тариф и оплата', 'Сменить тариф, счета', '/upgrade', 'credit-card'), ('Рефералы', '+30 дней Pro за каждого друга', '/referral', 'gift'),
                ('Сеансы', 'Где выполнен вход', '/sessions', 'key-round')]),
  ],
  logout='Выйти',
  cmdLabel='Поиск по сайту', cmdPh='Инструмент, страница или адрес сайта', cmdNav='выбрать', cmdOpen='открыть', cmdClose='закрыть',
  langRow='Язык',
  demoH='Шапка enterno.io: концепт, версия 2', demoLead='Весь функционал сайта в четырех меню: продукт, 69 инструментов с иконками и описаниями, ресурсы, а после входа — кабинет с понятным тарифом. Попробуйте: нажмите «/», откройте меню или переключитесь на «Вошел в аккаунт»: тогда появятся переключатели состояний — лимит почти исчерпан, открытый инцидент, платный тариф, несколько команд.',
  guest='Гость', member='Вошел в аккаунт',
  cards=[
   ('Инструменты читаются с первого взгляда', ['У каждой проверки своя иконка и описание в одну строку, как в каталоге /tools.', 'Вкладки разделов с иконками и числом проверок, первая — «Популярное».', 'В телефоне разделы раскрываются по одному, внутри — те же иконки и описания.']),
   ('Тариф и лимит понятны без догадок', ['Вместо «3/10» — «Мониторы 3 из 10» с полосой заполнения.', 'На кнопке кабинета написано «Тариф „Разведчик“».', 'Карточка тарифа короткая: занятые мониторы, все, что входит, и кнопка «Повысить тариф» с ценой следующего.']),
   ('Кабинет целиком, а не шесть ссылок', ['Меню аккаунта показывает все разделы кабинета: наблюдение, данные, подключения, аккаунт.', 'Разделы, которых нет в текущем тарифе, помечены, с какого тарифа они доступны.', 'Пункты без подписей читаются быстрее, «Добавить монитор» сверху, «Выйти» отдельной кнопкой внизу, рядом — состояние мониторов.']),
   ('Весь продукт в одном меню', ['Мониторинг, cron, статус-страницы, AI-видимость, SEO-регрессии, радар конкурентов.', 'API, MCP-сервер, интеграции, массовая проверка — отдельной колонкой для разработчиков.', 'В «Ресурсах» добавлены партнерская и реферальная программы.']),
  ],
  trendsH='Что взято из мировой практики',
  trends=[
   'Немного пунктов верхнего уровня: три меню и «Тарифы» отдельной ссылкой.',
   'Большие панели вместо вложенных выпадающих списков, с иконками и пояснениями под каждым пунктом.',
   'Одна главная кнопка в шапке: для гостя «Начать бесплатно», для вошедшего «Добавить монитор» в кабинете.',
   'Расход лимита виден там, где человек работает: в шапке и в меню аккаунта, с действием рядом.',
   'Поиск по всему сайту с клавиатуры: «/» и Ctrl K, как в сервисах для разработчиков.',
   'Меню открывается по клику и с клавиатуры, Esc закрывает, на телефоне — разделы по одному.',
  ],
  note='Прототип для согласования: ссылки ведут на настоящие страницы enterno.io, вход в аккаунт имитируется (имя и почта вымышлены). Инструменты, разделы кабинета и тарифы сняты с сайта 15.12.2026.',
  i18n=dict(grpAct='Быстрые действия', grpPop='Популярное', grpRecent='Недавние', grpTools='Инструменты', grpCheck='Проверить сайт', grpCab='Кабинет',
   chkHealth='Проверить %s в Health Score', none='По запросу «%s» ничего не нашлось. Откройте <a href="https://enterno.io/tools">все инструменты</a> или <a href="https://enterno.io/help">справку</a>.',
   menuOpen='Открыть меню', menuClose='Закрыть меню', allIn='Все в разделе', allTools='Все инструменты',
   actions=[['Создать аккаунт бесплатно', B + '/register', 'user', '', 'out'], ['Войти', B + '/login', 'log-out', '', 'out'],
            ['Добавить монитор', B + '/monitors', 'plus', '', 'in'], ['Тарифы', B + '/pricing', 'credit-card', '', '']],
   popular=['/health', '/ssl', '/dns', '/speed', '/whois', '/ping']),
 ),
 'en': dict(
  lang='en', title='enterno.io — header concept, version 2', skip='Skip to content',
  product='Product', tools='Tools', res='Resources', pricing='Pricing',
  search='Search the site', login='Sign in', signup='Start free', menu='Menu',
  navLabel='Main menu', langLabel='Site language',
  prod=[
   ('Watch your site', [
    ('Website monitoring', 'HTTP, SSL, ping and DNS 24/7, alerts in seconds', '/monitoring', 'activity'),
    ('Cron & background jobs', 'Get told when a job does not run on time', '/heartbeat', 'heart-pulse'),
    ('Status pages', 'A public uptime page for your customers', '/pricing#status-pages', 'monitor-check'),
    ('Performance', 'Response time graphs for your monitors', '/performance', 'trending-up'),
   ]),
   ('Grow in search', [
    ('AI visibility', 'Do ChatGPT, Perplexity and YandexGPT recommend you', '/ai-visibility', 'sparkles'),
    ('SEO & Release Guard', 'Know when a release breaks pages that earn traffic', '/seo-guard', 'search'),
    ('Competitor Radar', 'Competitor pricing and landing changes the same day', '/radar', 'radar'),
    ('Verified by Enterno', 'Domains passing every required check', '/verified', 'shield-check'),
   ]),
   ('For developers', [
    ('API', 'Every check and monitor over REST', '/api-docs', 'braces'),
    ('MCP server', 'Run checks from your AI assistant', '/mcp-server', 'cpu'),
    ('Integrations & alerts', 'Telegram, Slack, Discord, email, webhooks', '/integrations', 'plug'),
    ('Batch check', 'Up to 20 sites at once, CSV and JSON export', '/batch', 'list'),
    ('Monitoring IP addresses', 'For your firewall allowlist', '/monitoring-ips', 'shield'),
   ]),
  ],
  cardH='Free plan “Scout”', cardL=['10 monitors', 'Checks every 5 minutes', 'Alerts to Telegram and email', '69 tools, no limits'],
  cardBtn='Start free', cardNote='No card required',
  popular='Popular', toolsAllIn='All in section', toolsFoot='Looking for a specific check? Press <kbd>/</kbd> or <kbd>Ctrl</kbd> <kbd>K</kbd>', toolsAll='All tools',
  res_=[
   ('Learn', [('Articles', 'Deep dives and practical tips', '/articles', 'book-open'), ('How-to guides', 'Step-by-step instructions', '/how-to', 'compass'),
              ('Glossary', 'Terms in plain words', '/glossary', 'file-text'), ('Research', 'Data from thousands of sites', '/research', 'bar-chart-2')]),
   ('References', [('HTTP headers', 'What every header means', '/headers', 'file-code'), ('HTTP status codes', 'Every server response code', '/status-codes', 'list'),
                   ('SSL errors', 'Causes and fixes', '/ssl-errors', 'shield-x'), ('TCP/UDP ports', 'Which service runs on which port', '/ports', 'signal')]),
   ('Help & news', [('Help center', 'Answers to common questions', '/help', 'circle-help'), ('What’s new', 'Release history', '/changelog', 'history'),
                    ('Outages', 'What is down on the internet right now', '/outages', 'alert-triangle'), ('Comparisons', 'enterno.io vs other services', '/compare', 'scale')]),
   ('Company', [('About Enterno.io', 'Who we are and what we do', '/about', 'building-2'), ('Partner program', '30% of client payments for 12 months', '/partners', 'rocket'),
                ('Referral program', '+30 days of Pro for every friend', '/referral', 'gift'), ('Contact', 'Write to us', '/contact', 'mail')]),
  ],
  uName='Anna', uMail='anna@example.com', planName='Scout', planKind='free plan',
  btnPlan='Plan “Scout”', acctLabel='Dashboard and plan',
  usage='Monitors', usageOf='of', usageAria='Monitors: 3 of 10 used on the Scout plan. Open monitors',
  cab='Dashboard', cabOpen='Open dashboard', addMon='Add monitor',
  planCardH='Your plan', limits=[('Monitors', '3 of 10', 30), ('Check interval', 'every 5 minutes', None), ('History', '14 days', None), ('Check regions', '1', None)],
  cmpPlans='Compare plans', managePlan='Plan & billing', upgrade='Upgrade plan', inclH='Included',
  incl=['Checks every 5 minutes', '14 days of history', '1 check region', 'Batch check up to 10 addresses', 'Alerts to Telegram and email', '69 tools, no limits'],
  nextShort='“Explorer” for $5/mo: 30 monitors, checks every 3 minutes, 30 days of history',
  statusOk='3 monitors up, no open incidents',
  st=dict(
   usage={'free-low': ('3 of 10', 30), 'free-high': ('9 of 10', 90), 'paid-low': ('42 of 150', 28), 'paid-high': ('141 of 150', 94)},
   aria='Monitors: %s used on the %p plan. Open monitors', left={'free': '1 monitor left', 'paid': '9 monitors left'},
   plan={'free': 'Scout', 'paid': 'Navigator'}, btnPlan={'free': 'Plan “Scout”', 'paid': 'Plan “Navigator”'}),
  upShort='Upgrade', upAria='Upgrade plan: you are almost out of monitors',
  paidKind='paid plan', paidIncl=['Checks every minute', '90 days of history', '12 check regions', 'Batch check up to 50 addresses', 'RUM: visitor Web Vitals', 'Team of up to 5, weekly reports'],
  payNext='Next payment', payWhen='$19, January 15, 2027', payCard='Renews automatically, card •• 4242',
  statusInc='shop-romashka.ru has been down for 12 minutes', incSr='open incident',
  teamH='Workspace', teams=[('Personal', 'Just you'), ('Romashka online store', '5 members'), ('Sever agency', '3 members')],
  langNames=[('ru', 'Русский'), ('en', 'English')],
  stateH='Account state', stateL=[('usage', 'Almost out of monitors'), ('inc', 'Open incident'), ('plan', 'Paid plan'), ('teams', 'Several teams')],
  needPlan='from “Navigator”',
  cabGroups=[
   ('Monitoring', [('Monitors', 'Uptime, SSL, DNS, ping', '/monitors', 'activity'), ('Incidents', 'What went down and for how long', '/incidents', 'alert-triangle'),
                   ('Cron jobs', 'Alert when a job goes silent', '/heartbeat', 'heart-pulse'), ('Synthetic checks', 'Requests and browser scenarios on a schedule', '/synthetics', 'list-checks'),
                   ('Asset register', 'Domains and certificates, expiry dates', '/registry', 'calendar'), ('Performance', 'Monitor response times', '/performance', 'trending-up')]),
   ('Data', [('My domains', 'Every domain you watch', '/domains', 'globe'), ('Check history', 'Your tool runs', '/history', 'clock'),
             ('AI visibility', 'Projects and missed prompts', '/ai-visibility/projects', 'sparkles'), ('SEO & Release Guard', 'Pages a release broke', '/seo-guard', 'search'),
             ('Competitor Radar', 'Pricing and landing changes', '/radar', 'radar'), ('RUM', 'Web Vitals of real visitors', '/rum', 'gauge', 'pro'),
             ('SLA reports', 'Uptime for last month', '/sla-report', 'file-text')]),
   ('Connections', [('Status page', 'Public page for your customers', '/status-settings', 'monitor-check'), ('Integrations', 'Telegram, Slack, Discord, email', '/integrations', 'puzzle'),
                    ('API keys', 'Access to the REST API', '/integrations', 'braces'), ('Webhooks & logs', 'Log of sent alerts', '/monitor-logs', 'send'),
                    ('Monitoring IP addresses', 'For your firewall allowlist', '/monitoring-ips', 'shield')]),
   ('Account', [('Profile & settings', 'Name, email, password, notifications', '/settings', 'settings'), ('Team', 'Invite colleagues', '/team', 'users'),
                ('Plan & billing', 'Change plan, invoices', '/upgrade', 'credit-card'), ('Referrals', '+30 days of Pro for every friend', '/referral', 'gift'),
                ('Sessions', 'Where you are signed in', '/sessions', 'key-round')]),
  ],
  logout='Sign out',
  cmdLabel='Search the site', cmdPh='Tool, page or website address', cmdNav='select', cmdOpen='open', cmdClose='close',
  langRow='Language',
  demoH='enterno.io header: concept, version 2', demoLead='Everything the site does in four menus: product, 69 tools with icons and descriptions, resources, and once signed in, a dashboard with a clear plan. Try it: press “/”, open a menu or switch to “Signed in” to get state switches: almost out of monitors, open incident, paid plan, several teams.',
  guest='Guest', member='Signed in',
  cards=[
   ('Tools you can read at a glance', ['Every check has its icon and a one-line description, as in the /tools catalog.', 'Section tabs with icons and check counts; the first one is “Popular”.', 'On phones sections open one at a time, with the same icons and descriptions.']),
   ('Plan and limit without guessing', ['“3/10” becomes “Monitors 3 of 10” with a fill bar.', 'The dashboard button says “Plan “Scout””.', 'A short plan card: monitors used, everything included, and an “Upgrade plan” button with the next price.']),
   ('The whole dashboard, not six links', ['The account menu lists every dashboard section: monitoring, data, connections, account.', 'Sections your plan does not include say which plan unlocks them.', 'Items without captions scan faster, “Add monitor” on top, “Sign out” as its own button at the bottom next to monitor status.']),
   ('The whole product in one menu', ['Monitoring, cron, status pages, AI visibility, SEO regressions, competitor radar.', 'API, MCP server, integrations and batch check in a developer column.', '“Resources” now include the partner and referral programs.']),
  ],
  trendsH='What we took from industry practice',
  trends=[
   'Few top-level items: three menus and “Pricing” as its own link.',
   'Large panels instead of nested dropdowns, with an icon and a short line under every item.',
   'One primary button in the header: “Start free” for guests, “Add monitor” in the dashboard menu once signed in.',
   'Usage is visible where people work: in the header and the account menu, with the action next to it.',
   'Site-wide keyboard search: “/” and Ctrl K, as in developer tools.',
   'Menus open on click and from the keyboard, Esc closes them; on phones sections open one at a time.',
  ],
  note='Prototype for review: links go to real enterno.io pages, signing in is simulated (name and email are made up). Tools, dashboard sections and plans taken from the live site on 15.12.2026.',
  i18n=dict(grpAct='Quick actions', grpPop='Popular', grpRecent='Recent', grpTools='Tools', grpCheck='Check a site', grpCab='Dashboard',
   chkHealth='Check %s with Health Score', none='Nothing found for “%s”. Open <a href="https://enterno.io/en/tools">all tools</a> or the <a href="https://enterno.io/en/help">help center</a>.',
   menuOpen='Open menu', menuClose='Close menu', allIn='All in section', allTools='All tools',
   actions=[['Create a free account', B + '/en/register', 'user', '', 'out'], ['Sign in', B + '/en/login', 'log-out', '', 'out'],
            ['Add monitor', B + '/en/monitors', 'plus', '', 'in'], ['Pricing', B + '/en/pricing', 'credit-card', '', '']],
   popular=['/health', '/ssl', '/dns', '/speed', '/whois', '/ping']),
 ),
}


def ico(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"></use></svg>'


def url(lang, path):
    return B + (path if lang == 'ru' else ('/en' + path if path != '/' else '/en/'))


def item(lang, row, group, s, member=False):
    t, d, h, i = row[:4]
    tag = f'<em class="tag">{s["needPlan"]}</em>' if len(row) > 4 and row[4] == 'pro' else ''
    if member:  # меню кабинета: только название, описание остается для поиска
        return (f'<a class="p-item p-item--c" href="{url(lang, h)}" data-idx="{group}" data-icon="{i}" data-member="1" data-desc="{d}">'
                f'<span class="tile tile--sm">{ico(i)}</span><span><b>{t}{tag}</b></span></a>')
    return (f'<a class="p-item" href="{url(lang, h)}" data-idx="{group}" data-icon="{i}">'
            f'<span class="tile">{ico(i)}</span><span><b>{t}{tag}</b><small>{d}</small></span></a>')


def col(lang, title, rows, group, s, member=False):
    return f'<div class="p-col"><p class="p-title">{title}</p>' + ''.join(item(lang, r, group, s, member) for r in rows) + '</div>'


def dlist(lang, rows, s, compact=False):
    out = ''
    for r in rows:
        t, d, h, i = r[:4]
        tag = f'<em class="tag">{s["needPlan"]}</em>' if len(r) > 4 and r[4] == 'pro' else ''
        sm = '' if compact else f'<small>{d}</small>'
        out += f'<li><a href="{url(lang, h)}"><span class="tile tile--sm">{ico(i)}</span><span><b>{t}{tag}</b>{sm}</span></a></li>'
    return out


def dsec(sid, title, body, icon=None, sub=False):
    cls = 'd-sec d-sec--sub' if sub else 'd-sec'
    lead = f'<span class="tile tile--sm">{ico(icon)}</span>' if icon else ''
    return (f'<div class="{cls}"><button type="button" aria-expanded="false" aria-controls="{sid}">'
            f'<span class="d-sec__t">{lead}{title}</span>{ico("chev", "ico chev")}</button><div id="{sid}" hidden>{body}</div></div>')


def usage_bar(pct, label):
    a = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<span class="bar" {a}><span class="bar__fill" data-w="{pct}"></span></span>'


def build(lang):
    s = T[lang]
    sprite_syms = {**SPRITE, **EXTRA}
    sprite = '<svg width="0" height="0" class="sr-only" aria-hidden="true"><defs>' + ''.join(
        f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in sorted(sprite_syms.items())) + '</defs></svg>'
    langsw = (f'<div class="lang" role="group" aria-label="{s["langLabel"]}">'
              f'<a href="index.html" hreflang="ru" lang="ru" aria-current="{str(lang=="ru").lower()}">RU</a>'
              f'<a href="en.html" hreflang="en" lang="en" aria-current="{str(lang=="en").lower()}">EN</a></div>')
    cur = dict(s['langNames'])[lang]
    lang_opts = ''.join(
        f'<li><a href="{"index.html" if c == "ru" else "en.html"}" hreflang="{c}" lang="{c}" aria-current="{str(c == lang).lower()}">'
        f'<span>{n}</span>{ico("check", "ico ico--sm") if c == lang else ""}</a></li>' for c, n in s['langNames'])
    langdd = (f'<div class="lsel"><button type="button" class="lsel__btn" data-panel aria-expanded="false" aria-controls="p-lang">'
              f'{ico("globe", "ico ico--sm")}<span aria-hidden="true">{lang.upper()}</span><span class="sr-only">{s["langLabel"]}: {cur}</span>{ico("chev", "ico ico--sm chev")}</button>'
              f'<div class="panel panel--lang" id="p-lang" hidden><ul>{lang_opts}</ul></div></div>')
    cards = ''.join(f'<section class="card"><h2>{h}</h2><ul>' + ''.join(f'<li>{x}</li>' for x in li) + '</ul></section>' for h, li in s['cards'])
    trends = ''.join(f'<li>{x}</li>' for x in s['trends'])
    mn, mv, mp = s['limits'][0]
    use = (f'<div class="plan-use"><span>{mn}</span><b data-st-used>{mv}</b>{usage_bar(mp, f"{mn}: {mv}")}'
           f'<small class="plan-use__left high-only" data-st-left></small></div>')
    incl = ''.join(f'<li>{ico("check", "ico ico--sm")}{x}</li>' for x in s['incl'])
    pincl = ''.join(f'<li>{ico("check", "ico ico--sm")}{x}</li>' for x in s['paidIncl'])
    plan_card = (f'<div class="plan-card plan-free">'
                 f'<p class="plan-card__name"><span class="sr-only">{s["planCardH"]}: </span>{s["planName"]} <span class="pill">{s["planKind"]}</span></p>'
                 f'{use}<p class="sr-only">{s["inclH"]}</p><ul class="incl">{incl}</ul>'
                 f'<a class="btn btn--up btn--block" href="{url(lang, "/upgrade")}">{ico("zap", "ico ico--sm")}{s["upgrade"]}</a>'
                 f'<p class="plan-card__next">{s["nextShort"]}. <a href="{url(lang, "/pricing")}">{s["cmpPlans"]}</a></p></div>'
                 f'<div class="plan-card plan-paid">'
                 f'<p class="plan-card__name"><span class="sr-only">{s["planCardH"]}: </span>{s["st"]["plan"]["paid"]} <span class="pill pill--paid">{s["paidKind"]}</span></p>'
                 f'{use}<p class="sr-only">{s["inclH"]}</p><ul class="incl">{pincl}</ul>'
                 f'<div class="pay"><span>{s["payNext"]}</span><b>{s["payWhen"]}</b><small>{s["payCard"]}</small></div>'
                 f'<div class="plan-card__act"><a class="btn btn--up high-only" href="{url(lang, "/upgrade")}">{ico("zap", "ico ico--sm")}{s["upgrade"]}</a>'
                 f'<a class="btn btn--soft" href="{url(lang, "/upgrade")}">{ico("credit-card", "ico ico--sm")}{s["managePlan"]}</a></div></div>')

    def team_sw(sid):
        opts = ''.join(f'<li><button type="button" data-team="{k}" aria-current="{str(k == 0).lower()}"><span class="avatar avatar--sq" aria-hidden="true">{n[0]}</span>'
                       f'<span><b>{n}</b><small>{d}</small></span>{ico("check", "ico ico--sm team__ok")}</button></li>' for k, (n, d) in enumerate(s['teams']))
        n0, d0 = s['teams'][0]
        return (f'<div class="team teams-only"><button type="button" class="team__btn" aria-expanded="false" aria-controls="{sid}">'
                f'<span class="avatar avatar--sq" aria-hidden="true" data-team-ini>{n0[0]}</span><span><small>{s["teamH"]}</small><b data-team-name>{n0}</b></span>{ico("chev", "ico ico--sm chev")}</button>'
                f'<ul class="team__list" id="{sid}" hidden>{opts}</ul></div>')
    profile = (f'<div class="who"><span class="avatar avatar--lg" aria-hidden="true">{s["uName"][0]}</span>'
               f'<span><b>{s["uName"]}</b><small>{s["uMail"]}</small></span></div>')
    cab_cols = ''.join(col(lang, g, rows, s['cab'], s, member=True) for g, rows in s['cabGroups'])
    prod_cols = ''.join(col(lang, g, rows, s['product'], s) for g, rows in s['prod'])
    res_cols = ''.join(col(lang, g, rows, s['res'], s) for g, rows in s['res_'])
    card_l = ''.join(f'<li>{ico("check", "ico ico--sm")}{x}</li>' for x in s['cardL'])
    mon_used = s['limits'][0][1]

    d_cab = ''.join(dsec(f'd-cab-{k}', g, f'<ul>{dlist(lang, rows, s, compact=True)}</ul>', sub=True) for k, (g, rows) in enumerate(s['cabGroups']))
    d_prod = ''.join(f'<p class="d-sub">{g}</p><ul>{dlist(lang, rows, s)}</ul>' for g, rows in s['prod'])
    d_res = ''.join(f'<p class="d-sub">{g}</p><ul>{dlist(lang, rows, s)}</ul>' for g, rows in s['res_'])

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
<body data-auth="out" data-usage="low" data-inc="0" data-plan="free" data-teams="1">
{sprite}
<a class="skip" href="#main">{s["skip"]}</a>
<header class="hdr">
  <div class="hdr__in">
    <a class="logo" href="{url(lang, "/")}"><img src="logo.svg" alt="" width="32" height="32"><span>enterno<span>.io</span></span></a>
    <nav class="nav" aria-label="{s["navLabel"]}">
      <button type="button" class="nav__btn" data-panel aria-expanded="false" aria-controls="p-product">{s["product"]}{ico("chev", "ico ico--sm chev")}</button>
      <button type="button" class="nav__btn" data-panel aria-expanded="false" aria-controls="p-tools">{s["tools"]}{ico("chev", "ico ico--sm chev")}</button>
      <button type="button" class="nav__btn" data-panel aria-expanded="false" aria-controls="p-res">{s["res"]}{ico("chev", "ico ico--sm chev")}</button>
      <a class="nav__link" href="{url(lang, "/pricing")}" data-idx="{s["product"]}" data-icon="credit-card">{s["pricing"]}</a>
    </nav>
    <div class="act">
      <button type="button" class="search-trigger" data-cmd-open aria-label="{s["search"]} (Ctrl K)">{ico("search")}<span>{s["search"]}</span><kbd>/</kbd></button>
      {langdd}
      <a class="btn btn--ghost guest" href="{url(lang, "/login")}">{s["login"]}</a>
      <a class="btn btn--primary guest" href="{url(lang, "/register")}">{s["signup"]}</a>
      <a class="usage member" href="{url(lang, "/monitors")}" aria-label="{s["usageAria"]}">
        <span class="usage__top"><span class="usage__l">{s["usage"]}</span><b data-st-used>{mon_used}</b></span>{usage_bar(30, "")}
      </a>
      <a class="btn btn--up btn--sm up-cta member" href="{url(lang, "/upgrade")}" aria-label="{s["upAria"]}">{ico("zap", "ico ico--sm")}{s["upShort"]}</a>
      <button type="button" class="acct__btn member" data-panel aria-expanded="false" aria-controls="p-acct">
        <span class="avatar" aria-hidden="true">{s["uName"][0]}<span class="inc-dot"></span></span>
        <span class="acct__txt"><b>{s["uName"]}</b><small data-st-plan-btn>{s["btnPlan"]}</small></span>{ico("chev", "ico ico--sm chev")}
        <span class="sr-only">— {s["acctLabel"]}<span class="inc-only">, {s["incSr"]}</span></span>
      </button>
      <button type="button" class="icon-btn only-m" data-cmd-open aria-label="{s["search"]}">{ico("search")}</button>
      <button type="button" class="icon-btn only-m" id="burger" aria-expanded="false" aria-controls="drawer" aria-label="{s["i18n"]["menuOpen"]}"><svg class="ico" aria-hidden="true"><use href="#i-menu"></use></svg></button>
    </div>
  </div>

  <div class="panel panel--product" id="p-product" hidden>
    <div class="panel__in">
      {prod_cols}
      <aside class="p-card guest"><h3>{s["cardH"]}</h3><ul class="checks">{card_l}</ul><a class="btn btn--primary" href="{url(lang, "/register")}">{s["cardBtn"]}</a><span class="p-card__note">{s["cardNote"]}</span></aside>
    </div>
  </div>
  <div class="panel panel--tools" id="p-tools" hidden>
    <div class="panel__in">
      <div class="cats" role="tablist" aria-orientation="vertical" aria-label="{s["tools"]}"></div>
      <div class="tpane">
        <div class="tpane__head"><h3 id="tpane-h"></h3><a id="tpane-all" href="{url(lang, "/tools")}">{s["toolsAllIn"]}</a></div>
        <div class="tlist" id="tlist" role="tabpanel" aria-labelledby="tpane-h"></div>
      </div>
      <div class="tools-foot"><span>{s["toolsFoot"]}</span><a href="{url(lang, "/tools")}">{s["toolsAll"]}: <span data-tools-total></span></a></div>
    </div>
  </div>
  <div class="panel panel--res" id="p-res" hidden>
    <div class="panel__in">{res_cols}</div>
  </div>
  <div class="panel panel--acct member" id="p-acct" hidden>
    <div class="panel__in">
      <div class="acct-side">{profile}{team_sw("team-p")}{plan_card}</div>
      <div class="acct-main">
        <div class="acct-main__head"><a class="cab-link" href="{url(lang, "/dashboard")}" data-idx="{s["cab"]}" data-icon="layout-dashboard" data-member="1">{ico("layout-dashboard")}{s["cabOpen"]}</a>
          <a class="btn btn--primary" href="{url(lang, "/monitors")}">{ico("plus", "ico ico--sm")}{s["addMon"]}</a></div>
        <div class="acct-cols">{cab_cols}</div>
        <div class="acct-main__foot"><a class="status-line" href="{url(lang, "/incidents")}"><span class="dot" aria-hidden="true"></span><span class="ok-only">{s["statusOk"]}</span><span class="inc-only">{s["statusInc"]}</span></a>
          <a class="btn btn--out" href="{url(lang, "/logout")}">{ico("log-out", "ico ico--sm")}{s["logout"]}</a></div>
      </div>
    </div>
  </div>
</header>

<div class="drawer" id="drawer" hidden>
  <div class="d-acct guest">
    <a class="btn btn--primary btn--block" href="{url(lang, "/register")}">{s["signup"]}</a>
    <a class="btn btn--ghost btn--block" href="{url(lang, "/login")}">{s["login"]}</a>
  </div>
  <div class="d-acct member">
    {profile}{team_sw("team-d")}
    <a class="status-line" href="{url(lang, "/incidents")}"><span class="dot" aria-hidden="true"></span><span class="ok-only">{s["statusOk"]}</span><span class="inc-only">{s["statusInc"]}</span></a>
    <a class="d-usage" href="{url(lang, "/monitors")}" aria-label="{s["usageAria"]}"><span><span class="usage__l" data-st-plan-btn>{s["btnPlan"]}</span><b>{s["usage"]} <span data-st-used>{mon_used}</span></b></span>{usage_bar(30, "")}</a>
    <a class="btn btn--primary btn--block" href="{url(lang, "/monitors")}">{ico("plus", "ico ico--sm")}{s["addMon"]}</a>
  </div>
  <button type="button" class="d-search" data-cmd-open>{ico("search")}{s["search"]}</button>
  <div class="member">{dsec("d-cab", s["cab"], f'<a class="d-row" href="{url(lang, "/dashboard")}">{ico("layout-dashboard")}{s["cabOpen"]}</a>{d_cab}<div class="d-plan">{plan_card}</div>')}</div>
  {dsec("d-product", s["product"], d_prod)}
  {dsec("d-tools", s["tools"], f'<div id="d-tools-list"></div><a class="d-row" href="{url(lang, "/tools")}">{ico("layout-dashboard")}{s["toolsAll"]}: <span data-tools-total></span></a>')}
  {dsec("d-res", s["res"], d_res)}
  <a class="d-link" href="{url(lang, "/pricing")}">{s["pricing"]}</a>
  <div class="d-out member"><a class="btn btn--out btn--block" href="{url(lang, "/logout")}">{ico("log-out", "ico ico--sm")}{s["logout"]}</a></div>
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
    <button type="button" class="chip" data-set-auth="in" aria-pressed="false">{ico("layout-dashboard")}{s["member"]}</button>
  </div>
  <div class="demo-ctl demo-ctl--st member" role="group" aria-label="{s["stateH"]}">
    {''.join(f'<button type="button" class="chip chip--sm" data-st="{k}" aria-pressed="false">{n}</button>' for k, n in s['stateL'])}
  </div>
  <div class="grid">{cards}</div>
  <section class="trends"><h2>{s["trendsH"]}</h2><ul>{trends}</ul></section>
  <p class="note">{s["note"]}</p>
</main>
<script>window.ENT_I18N = {{ "{lang}": {json.dumps({**s["i18n"], "st": s["st"]}, ensure_ascii=False)} }};</script>
<script src="tools-data.js"></script>
<script src="header.js"></script>
</body>
</html>
'''
    return html


for lang, name in (('ru', 'index.html'), ('en', 'en.html')):
    (D / name).write_text(build(lang), encoding='utf-8')
    print('собран', name)
