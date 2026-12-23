"""Case studies and the free-trial page in Russian (/ru/cases/*, /freetrial/ru/) — content from the old Tilda pages.

The English versions, which own the main URLs (/cases/*, /freetrial/), are in pages_cases_en.py.
"""
from kit import *  # noqa

PHOTO_GUTS = 'https://static.tildacdn.info/tild3031-3934-4536-a434-316339386338/photo_2024-08-07_140.jpeg'
PHOTO_KARTSEV = 'https://static.tildacdn.info/tild6336-3231-4837-b036-303365323963/photo_2024-08-07_140.jpeg'
PHOTO_TIPUNOVA = 'https://static.tildacdn.info/tild6234-3732-4462-b339-333261373734/photo_2024-08-07_140.jpeg'
LOGOS = [('/assets/img/landing-e05d9a080f.webp', 'Кулиговская и партнёры'), ('/assets/img/landing-655ae0baf8.webp', 'Oazis Estate'),
         ('/assets/img/landing-342e0ebbdc.webp', 'Лайтхаус'), ('/assets/img/landing-d490dfa4cd.webp', 'DOM Group'),
         ('/assets/img/landing-195ce2570e.webp', 'АИС — Анапа Инвест Строй')]

Q_GUTS = dict(
    text='Данный продукт — это настоящее ноу-хау в контроле качества нашего отдела продаж и техподдержки. Позволяет сэкономить '
         'огромные деньги и не раздувать штат лишними людьми либо аутсорс-компаниями. Теперь РОП и руководитель службы поддержки '
         'могут получать отчёты по работе сотрудников хоть каждый час и всегда быть в курсе, что происходит в отделе. Также сервис '
         'незаменим в контроле сотрудников на удалёнке, и это единственный вариант получить 100% контроль над каждым звонком, каждым '
         'сообщением, которое ваши сотрудники отправляют клиентам. Ни одна аутсорс-компания не даст вам такого детального отчёта ни за '
         'какие деньги. Так что пока эта тема — ноу-хау и мало кто о ней знает, нужно входить в процесс и максимально это использовать, '
         'пока об этом не догадались конкуренты.',
    name='Валерий Гуц', role='Генеральный директор', link='https://portalbilet.ru', photo=PHOTO_GUTS)
Q_KARTSEV = dict(
    text='Раньше на прослушку звонков и выявление ошибок у менеджеров я тратил в среднем 30% своего времени, что не позволяло мне '
         'заниматься задачами по развитию. Также из-за того, что не все звонки я успевал прослушать в тот же день, они откладывались '
         'на следующий. Иногда это приводило к тому, что клиент уходил работать в другую компанию. Мы хотели решить эту проблему, '
         'наняв сотрудника по контролю качества звонков, но, перебрав несколько кандидатов, я понял, что хороший сотрудник очень дорого '
         'обходится компании, а ещё всегда есть риск, что он уволится и нового придётся долго обучать. Поэтому мы приняли решение '
         'использовать Gale. Это позволило нам в разы дешевле выявлять ошибки менеджеров, снизить стоимость лида и увеличить объём '
         'выручки, а также сильно сэкономило моё время.',
    name='Данила Карцев', role='Руководитель отдела продаж, Дом Групп Про', link='https://domgroup-msk.ru/', photo=PHOTO_KARTSEV)
Q_TIPUNOVA = dict(
    text='Супер ребята! Продукт заменяет РОПа на 90%. Благодаря аналитике навели порядок в отделе продаж и маркетинге. Пришло '
         'понимание, куда ушли клиенты)) Рекомендую для внедрения собственникам небольших компаний и огромных корпораций!',
    name='Анна Типунова', role='Коммерческий директор, Анапа Инвест Строй', link='https://www.invest-anapa.ru', photo=PHOTO_TIPUNOVA)

CASES = [
    dict(value='+5%', title='Как увеличить выручку на 5% с того же объёма трафика?', tags=['B2C', 'E-commerce'], href='/ru/cases/portalbilet/'),
    dict(value='+15%', title='Как увеличить конверсию во встречу на 15%?', tags=['B2C', 'Строительство'], href='/ru/cases/domgroup/'),
    dict(value='+3 п.п.', title='Как увеличить долю целевых лидов на 3 процентных пункта?', tags=['B2C', 'Строительство'], href='/ru/cases/domgroup/'),
    dict(value='×2,5', title='Как сократить негатив в обращениях в 2,5 раза?', tags=['B2C', 'E-commerce'], href='/ru/cases/portalbilet/'),
]


LABELS = {
    'ru': dict(kicker='Кейс внедрения Gale AI', demo='Забронировать демо', all='Все кейсы', index='/ru/cases/', about='О клиенте',
               problem='Проблема', found='Что удалось выяснить', changes='Какие изменения внесли', results='Результаты',
               quote='Отзыв клиента', other='Другие кейсы', more='Смотреть кейс →', after='Результат после внедрения'),
    'en': dict(kicker='Gale AI case study', demo='Book a demo', all='All case studies', index='/cases/', about='About the client',
               problem='The problem', found='What we found', changes='What changed', results='Results',
               quote='Client feedback', other='More case studies', more='View the case →', after='Results after rollout'),
}


def result_card(items, label=LABELS['ru']['after']):
    """Dark hero aside with the headline results."""
    rows = ''.join(f'<div style="display:flex;flex-direction:column;gap:6px;padding:22px;border-radius:16px;background:var(--dark-card);border:1px solid var(--dark-line)">'
                   f'<b style="font-family:var(--font-head);font-size:clamp(40px,5vw,56px);line-height:1;color:var(--dark-accent);letter-spacing:-0.03em">{esc(v)}</b>'
                   f'<span style="color:var(--dark-text)">{esc(l)}</span></div>' for v, l in items)
    return (f'<div style="background:var(--dark);color:#fff;border-radius:24px;padding:24px;display:flex;flex-direction:column;gap:12px">'
            f'<span style="font-weight:600;font-size:15px;color:var(--dark-text)">{esc(label)}</span>{rows}</div>')


def alts_for(path):
    """EN lives at /cases/..., RU at /ru/cases/..."""
    en = path.removeprefix('/ru')
    return {'ru': '/ru' + en, 'en': en}


def case_page(*, lang='ru', path, title, h1, tags, results, about, client_stats, problem, found, changes, result_text, outcome, quote_, other, desc):
    t = LABELS[lang]
    body = hero(h1, kicker=t['kicker'], tags=tags, aside=result_card(results, t['after']),
                buttons=[(t['demo'], CALENDLY, 'primary'), (t['all'], t['index'], 'ghost')])
    body += section(split(text_block(t['about'], about), stats(client_stats)), tone='')
    body += section(f'<p class="lead" style="max-width:860px">{txt(problem)}</p>', title=t['problem'], tone='white')
    body += section(cards([dict(num=i + 1, text=x) for i, x in enumerate(found)], min=250), title=t['found'], tone='')
    body += section(cards([dict(icon='check', text=x) for x in changes], min=250), title=t['changes'], tone='white')
    body += section(stats(outcome), title=t['results'], lead=result_text, tone='dark')
    body += section(quote(**quote_), title=t['quote'], tone='white')
    body += section(case_cards(other, t['more']), title=t['other'])
    body += cta(lang)
    return dict(lang=lang, path=path, title=title, description=desc, body=body,
                alts=alts_for(path))


DOMGROUP = case_page(
    path='/ru/cases/domgroup/',
    title='Кейс Дом Групп Про: +15% к конверсии во встречу — Gale AI',
    desc='Кейс внедрения Gale AI. B2C, строительство: как увеличить конверсию во встречу на 15% и долю целевых лидов на 3 п.п.',
    h1='Как увеличить конверсию во встречу на 15%?',
    tags=['B2C', 'Строительство', 'Дом Групп Про'],
    results=[('+15%', 'выросла конверсия в КЭВ (встреча онлайн или в офисе)'), ('+3 п.п.', 'выросла доля целевых лидов')],
    about='Domgroup.pro — компания, специализирующаяся на строительстве частных домов в Московской области.',
    client_stats=[('8', 'менеджеров в отделе продаж'), ('30%', 'времени руководитель отдела продаж тратил на ручную прослушку звонков')],
    problem='РОП тратил около 12 часов в неделю на прослушивание звонков, при этом не видя полной картины: физически не получалось '
            'оперативно всё прослушать и дать рекомендации. Часть лидов была ошибочно квалифицирована, из-за чего некоторые '
            'рекламные каналы неправильно оптимизировались.',
    found=['Автоматизировали сегментацию входящего трафика на целевых и нецелевых лидов — за счёт этого лучше оптимизировали '
           'рекламные каналы и получили целевых клиентов по более низкой стоимости.',
           'Увидели самые частые ошибки менеджеров на этапе разговора.',
           'Выявили самые частые вопросы клиентов.',
           'Увидели, какие подходы и фразы увеличивают конверсию в КЭВ (ключевой этап воронки).'],
    changes=['Провели личные встречи с каждым менеджером, чтобы повысить качество работы по выявленным данным.',
             'Провели тренинг по отработке ключевых возражений и ответам на частые вопросы.',
             'Внедрили более точную систему сегментации лидов, чтобы находить самых перспективных клиентов.',
             'Подготовили презентацию с ответами на 30 самых частых вопросов клиентов.',
             'Внедрили строгий контроль за соблюдением чек-листов, отработкой возражений и общим качеством общения.'],
    result_text='На момент написания кейса прошло 4 месяца после внедрения.',
    outcome=[('+15%', 'выросла конверсия в КЭВ (встреча онлайн или в офисе)'), ('+3 п.п.', 'выросла доля целевых лидов')],
    quote_=Q_KARTSEV,
    other=[CASES[0], CASES[3]],
)

PORTALBILET = case_page(
    path='/ru/cases/portalbilet/',
    title='Кейс Portalbilet: +5% к выручке с того же трафика — Gale AI',
    desc='Кейс внедрения Gale AI. B2C, e-commerce: как увеличить месячную выручку на 5% и сократить негатив в обращениях в 2,5 раза.',
    h1='Как увеличить месячную выручку на 5%?',
    tags=['B2C', 'E-commerce', 'Portalbilet.ru'],
    results=[('+5%', 'выросла месячная выручка с теми же затратами на привлечение'), ('×2,5', 'меньше негатива в обращениях')],
    about='Portalbilet.ru — первый в России онлайн-сервис по продаже билетов на мероприятия: от концертов и театральных '
          'постановок до спортивных событий и экскурсий.',
    client_stats=[('10', 'менеджеров в отделе продаж'), ('40 000', 'минут разговоров в месяц')],
    problem='Не было нормального контроля работы сотрудников отдела продаж и технической поддержки. Не было понимания, из-за чего '
            'клиенты уходят к конкурентам. Пробовали внедрить контроль качества на аутсорсе, но получили негативный опыт.',
    found=['Частые гневные обращения из-за долгого и сложного возврата денежных средств.',
           'Множество клиентов жаловались на неполучение билетов.',
           'Низкое качество общения с клиентами, что приводило к непониманию и недовольству.',
           'Менеджеры не старались удержать клиента и не предлагали альтернативы, когда не было билетов на желаемое мероприятие.'],
    changes=['Усилили работу с возвратами: сократили время обработки запроса и упростили процедуру.',
             'Добавили в личный кабинет статус получения билета, чтобы клиенты понимали, на каком этапе билет, и не переживали, что их «кинули».',
             'Провели беседы с сотрудниками для улучшения качества общения с клиентами, обновили скрипты.',
             'Провели тренинг: научили удерживать клиента, когда нет билетов на желаемые мероприятия и места.'],
    result_text='На момент написания кейса прошло 3 месяца после внедрения. Мы продолжаем наблюдать за показателями и уверены, '
                'что впереди ещё более крутые результаты.',
    outcome=[('×2,5', 'меньше негатива в обращениях в поддержку'), ('+5%', 'выросла месячная выручка с того же маркетингового бюджета')],
    quote_=Q_GUTS,
    other=[CASES[1], CASES[2]],
)

CASES_INDEX = dict(
    lang='ru', path='/ru/cases/', title='Кейсы внедрения Gale AI',
    description='Как компании увеличивают выручку и конверсию с помощью ИИ-аналитики звонков Gale AI: кейсы Portalbilet и Дом Групп Про.',
    alts=alts_for('/ru/cases/'),
    body=hero('Кейсы внедрения Gale AI', 'Как наши клиенты находят точки роста в звонках и превращают их в выручку.',
              kicker='Кейсы', buttons=[('Забронировать демо', CALENDLY, 'primary'), ('Протестировать бесплатно', '/freetrial/ru/', 'ghost')])
    + section(case_cards(CASES), tone='')
    + section(quotes([Q_GUTS, Q_KARTSEV, Q_TIPUNOVA], min=320), title='Отзывы', tone='white')
    + section(logos(LOGOS), title='Нам доверяют', tone='')
    + cta('ru'),
)

FREETRIAL = dict(
    lang='ru', path='/freetrial/ru/', title='Бесплатное тестирование Gale AI — что нужно',
    description='Что нужно для бесплатного тестирования Gale AI: NDA, выгрузка звонков и скрипты. Результат — через 7 дней.',
    alts={'ru': '/freetrial/ru/', 'en': '/freetrial/'},
    body=hero('Что нужно для бесплатного тестирования?', 'Результат тестирования будет готов через 7 дней после того, как мы получим звонки для анализа.',
              kicker='Бесплатный тест', buttons=[('Хочу тест', CALENDLY, 'primary'), ('Как выглядит платформа', '/ru/#gale-platform', 'ghost')],
              aside=result_card([('7 дней', 'и вы получите разбор своих звонков'), ('0 ₽', 'стоимость тестирования')], 'Бесплатный тест'))
    + section(steps([
        ('NDA', 'Мы подпишем с вами NDA, чтобы ваши данные были в безопасности.'),
        ('Звонки', 'Выгрузка аудиозвонков из вашей телефонии в любом формате.'),
        ('Скрипты', 'Чтобы проанализировать звонки, мы запросим скрипты или скелеты разговоров, которые вы используете в работе, '
                    'и любую дополнительную информацию, которую посчитаете полезной.'),
    ]), title='Три шага до результата', tone='white')
    + section(case_cards(CASES[:3]), title='Что получают клиенты', lead='Примеры результатов после внедрения Gale AI.', tone='')
    + cta('ru', title='Запустим бесплатный тест', text='Выберите удобное время — обсудим ваши звонки и задачи и подготовим тестирование.',
          primary=('Хочу тест', CALENDLY)),
)

PAGES = [CASES_INDEX, DOMGROUP, PORTALBILET, FREETRIAL]
