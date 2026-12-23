"""Case studies and the free-trial page in English (/cases/*, /freetrial/) — translation of pages_cases.py."""
from kit import *  # noqa
from pages_cases import LABELS, LOGOS as LOGOS_RU, PHOTO_GUTS, PHOTO_KARTSEV, PHOTO_TIPUNOVA, alts_for, case_page, result_card

L = LABELS['en']
LOGOS = [(src, alt) for (src, _), alt in zip(LOGOS_RU, ['Kuligovskaya & Partners', 'Oazis Estate', 'Lighthouse', 'DOM Group',
                                                        'AIS — Anapa Invest Stroy'])]

Q_GUTS = dict(
    text='This product is real know-how in quality control for our sales and technical support teams. It saves a huge amount of money '
         'and means you don’t have to bloat your headcount or hire outsourcing companies. Our head of sales and head of support can now '
         'get reports on their teams’ work as often as every hour and always know what is going on in the department. The service is also '
         'indispensable for overseeing remote employees, and it is the only way to get 100% control over every call and every message '
         'your employees send to customers. No outsourcing company will give you a report this detailed for any money. So while this is '
         'still know-how that few people have heard of, get in and make the most of it before your competitors catch on.',
    name='Valery Guts', role='CEO', link='https://portalbilet.ru', photo=PHOTO_GUTS)
Q_KARTSEV = dict(
    text='I used to spend about 30% of my time listening to calls and spotting reps’ mistakes, which left me no room for growth projects. '
         'And because I couldn’t get through every call the same day, some were put off until the next. Sometimes that meant the client '
         'went to another company. We wanted to solve this by hiring a call quality specialist, but after going through several '
         'candidates I realized that a good one costs the company a lot, and there is always a risk that they quit and you have to spend '
         'a long time training someone new. So we decided to use Gale. It let us spot reps’ mistakes at a fraction of the cost, lower our '
         'cost per lead and grow revenue, and it saved me a lot of time.',
    name='Danila Kartsev', role='Head of Sales, Dom Group Pro', link='https://domgroup-msk.ru/', photo=PHOTO_KARTSEV)
Q_TIPUNOVA = dict(   # same wording as on the English home page
    text='Amazing team! The product does 90% of a head of sales’ job. Thanks to the analytics, we brought order to our sales and marketing '
         'and finally understood where our customers were going. I recommend it to owners of small businesses and huge corporations alike!',
    name='Anna Tipunova', role='Chief Commercial Officer, Anapa Invest Stroy', link='https://www.invest-anapa.ru', photo=PHOTO_TIPUNOVA)

CASES = [
    dict(value='+5%', title='How to grow revenue 5% from the same traffic', tags=['B2C', 'E-commerce'], href='/cases/portalbilet/'),
    dict(value='+15%', title='How to lift call-to-meeting conversion by 15%', tags=['B2C', 'Construction'], href='/cases/domgroup/'),
    dict(value='+3 pp', title='How to raise the share of qualified leads by 3 percentage points', tags=['B2C', 'Construction'], href='/cases/domgroup/'),
    dict(value='÷2.5', title='How to cut negative feedback 2.5×', tags=['B2C', 'E-commerce'], href='/cases/portalbilet/'),
]

DOMGROUP = case_page(
    lang='en', path='/cases/domgroup/',
    title='Dom Group Pro case study: +15% call-to-meeting conversion — Gale AI',
    desc='Gale AI case study. B2C, construction: how to lift call-to-meeting conversion by 15% and the share of qualified leads by 3 pp.',
    h1='How to lift call-to-meeting conversion by 15%',
    tags=['B2C', 'Construction', 'Dom Group Pro'],
    results=[('+15%', 'conversion to a meeting (online or in the office)'), ('+3 pp', 'share of qualified leads')],
    about='Domgroup.pro is a company that builds private houses in the Moscow region.',
    client_stats=[('8', 'reps in the sales team'), ('30%', 'of the head of sales’ time went into listening to calls manually')],
    problem='The head of sales spent about 12 hours a week listening to calls and still didn’t see the full picture: it was physically '
            'impossible to get through everything quickly and give recommendations. Some leads were qualified incorrectly, '
            'so some ad channels were being optimized the wrong way.',
    found=['Automated the split of incoming traffic into qualified and unqualified leads, which helped optimize ad channels better '
           'and bring in the right customers at a lower cost.',
           'Saw the most common mistakes reps make during a call.',
           'Identified the questions customers ask most often.',
           'Saw which approaches and phrases increase conversion to a meeting, the key stage of the funnel.'],
    changes=['Held one-on-one meetings with every rep to improve their work based on the findings.',
             'Ran a training session on handling key objections and answering common questions.',
             'Introduced a more accurate lead segmentation system to find the most promising customers.',
             'Prepared a presentation answering the 30 most common customer questions.',
             'Introduced strict control over checklists, objection handling and the overall quality of communication.'],
    result_text='At the time of writing, 4 months had passed since the rollout.',
    outcome=[('+15%', 'conversion to a meeting (online or in the office)'), ('+3 pp', 'share of qualified leads')],
    quote_=Q_KARTSEV,
    other=[CASES[0], CASES[3]],
)

PORTALBILET = case_page(
    lang='en', path='/cases/portalbilet/',
    title='Portalbilet case study: +5% revenue from the same traffic — Gale AI',
    desc='Gale AI case study. B2C, e-commerce: how to grow monthly revenue by 5% and cut negative feedback 2.5×.',
    h1='How to grow monthly revenue by 5%',
    tags=['B2C', 'E-commerce', 'Portalbilet.ru'],
    results=[('+5%', 'monthly revenue with the same acquisition spend'), ('÷2.5', 'negative feedback in customer requests')],
    about='Portalbilet.ru is Russia’s first online service for event tickets, from concerts and theater to sports events and guided tours.',
    client_stats=[('10', 'reps in the sales team'), ('40,000', 'minutes of calls per month')],
    problem='There was no proper oversight of the sales and technical support teams, and no understanding of why customers were leaving '
            'for competitors. The company had tried outsourced quality control, but the experience was negative.',
    found=['Frequent angry requests caused by slow and complicated refunds.',
           'Many customers complained that they hadn’t received their tickets.',
           'Poor communication with customers, which led to misunderstandings and frustration.',
           'Reps didn’t try to retain the customer or offer alternatives when tickets for the desired event were sold out.'],
    changes=['Improved refunds: shortened the processing time and simplified the procedure.',
             'Added a ticket delivery status to the customer account, so customers can see what stage their ticket is at and don’t worry '
             'that they’ve been scammed.',
             'Talked with employees to improve communication with customers, and updated the scripts.',
             'Ran a training session on retaining customers when there are no tickets for the events or seats they want.'],
    result_text='At the time of writing, 3 months had passed since the rollout. We keep tracking the metrics and are confident '
                'that even better results are ahead.',
    outcome=[('÷2.5', 'negative feedback in support requests'), ('+5%', 'monthly revenue from the same marketing budget')],
    quote_=Q_GUTS,
    other=[CASES[1], CASES[2]],
)

CASES_INDEX = dict(
    lang='en', path='/cases/', title='Gale AI case studies',
    description='How companies grow revenue and conversion with Gale AI call analytics: the Portalbilet and Dom Group Pro case studies.',
    alts=alts_for('/cases/'),
    body=hero('Gale AI case studies', 'How our clients find growth opportunities in their calls and turn them into revenue.',
              kicker='Case studies', buttons=[('Book a demo', CALENDLY, 'primary'), ('Try it free', '/freetrial/', 'ghost')])
    + section(case_cards(CASES, L['more']), tone='')
    + section(quotes([Q_GUTS, Q_KARTSEV, Q_TIPUNOVA], min=320), title='What clients say', tone='white')
    + section(logos(LOGOS), title='Trusted by', tone='')
    + cta('en'),
)

FREETRIAL = dict(
    lang='en', path='/freetrial/', title='Gale AI free trial — what you need',
    description='What you need for a free Gale AI trial: an NDA, a call export and your scripts. Results in 7 days.',
    alts={'ru': '/freetrial/ru/', 'en': '/freetrial/'},
    body=hero('What do you need for a free trial?', 'Your results will be ready 7 days after we receive the calls to analyze.',
              kicker='Free trial', buttons=[('Start a free trial', CALENDLY, 'primary'), ('See the platform', '/#gale-platform', 'ghost')],
              aside=result_card([('7 days', 'and you get an analysis of your calls'), ('$0', 'trial cost')], 'Free trial'))
    + section(steps([
        ('NDA', 'We sign an NDA with you to keep your data safe.'),
        ('Calls', 'An export of call recordings from your telephony system, in any format.'),
        ('Scripts', 'To analyze the calls, we’ll ask for the scripts or call outlines you use, plus any other information you find useful.'),
    ]), title='Three steps to results', tone='white')
    + section(case_cards(CASES[:3], L['more']), title='What clients get', lead='Examples of results after rolling out Gale AI.', tone='')
    + cta('en', title='Let’s start your free trial', text='Pick a time that suits you. We’ll discuss your calls and goals and set up the trial.',
          primary=('Start a free trial', CALENDLY)),
)

PAGES = [CASES_INDEX, DOMGROUP, PORTALBILET, FREETRIAL]
