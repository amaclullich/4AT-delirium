"""Narration script for 'Delirium in 2 minutes'.

Each clip is one narrated phrase: 'say' is what the voice reads ({4AT} and
{AMT4} are replaced by hand-written phonemes), 'cap' is the on-screen caption.
Sources for every claim are listed in CHAPTERS and shown in the transcript.
"""
CHAPTERS = [
    dict(id='what', title='What it is', clips=[
        ('1a', 'Delirium is an acute disturbance of attention and awareness, caused by physical illness, surgery, or medication.'),
        ('1b', 'It develops over hours to days, and it fluctuates.'),
        ('1c', 'Some patients are agitated. More often, they are quiet and drowsy, easily mistaken for tiredness or depression.'),
    ], src='DSM-5 criteria. Subtypes: Geriatric Medicine Research Collaborative, BMC Med 2019;17:229 (58.6% hypoactive). Mistaken for depression: Farrell KR, Ganzini L, Arch Intern Med 1995;155:2459–64 (41.8% of older inpatients referred for depression were delirious).'),
    dict(id='common', title='How common', clips=[
        ('2a', 'On medical wards, nearly one in four older patients has delirium.'),
    ], src='Wu CR et al., Int J Nurs Stud 2025;162:104959 (35 studies, 12,097 patients; pooled prevalence 23.6%, 95% CI 19–29%).'),
    dict(id='serious', title='Why it matters', clips=[
        ('3a', 'It is serious.'),
        ('3b', 'Delirium is linked to twice the risk of death, and to falls, longer stays, long-term care, and later dementia.'),
        ('3c', 'For patients and families, it is often frightening.'),
    ], src='Witlox J et al., JAMA 2010;304:443–51 (death HR 1.95; institutionalisation OR 2.41; dementia). GMRC, BMC Med 2019;17:229 (+3.45 days in hospital). Sillner AY et al., Clin Geriatr Med 2019;35:221–36 (falls). Partridge JS et al., Int J Geriatr Psychiatry 2013 (distress).'),
    dict(id='missed', title='Often missed', clips=[
        ('4a', 'Yet in routine care, about two in three cases are not recognised.'),
        ('4b', 'Where patients were screened, delirium was far more likely to be recognised.'),
    ], src='GMRC, BMC Med 2019;17:229 (usual care recognised 34.2% of cases; screening associated with recognition, OR 5.47, 95% CI 2.67–11.21). Inouye SK et al., Arch Intern Med 2001;161:2467–73 (nurses identified 31% of patients with delirium).'),
    dict(id='4at', title='The 4AT', clips=[
        ('5a', 'The {4AT} is a rapid test for delirium, with four items.'),
        ('5b', 'Alertness.'),
        ('5c', 'The {AMT4}: age, date of birth, place, and year.'),
        ('5d', 'Attention: the months of the year, backwards.'),
        ('5e', 'And acute change, or fluctuating course.'),
        ('5f', 'It takes about two minutes, and needs no special training.'),
        ('5g', 'A score of four or more suggests possible delirium.'),
        ('5h', 'In seventeen studies, sensitivity and specificity were both about eighty-eight per cent.'),
        ('5i', 'Use it on admission, and whenever someone seems different.'),
    ], src='Tieges Z et al., Age Ageing 2021;50:733–43 (17 studies, 3,702 observations; sensitivity 0.88, 95% CI 0.80–0.93; specificity 0.88, 0.82–0.92). Shenkin SD et al., BMC Med 2019;17:138 (no special training). Median time 109 s: Pouw MA et al., Aging Clin Exp Res 2023.'),
    dict(id='act', title='Act on it', clips=[
        ('6a', 'A positive result needs action.'),
        ('6b', 'It can be the first sign of serious illness, such as sepsis, and often has more than one cause.'),
        ('6c', 'Review medicines, and look for infection, pain, dehydration, bladder and bowel problems, and metabolic disturbance.'),
    ], src='Inouye SK et al., Lancet 2014;383:911–22. Wilson JE et al., Nat Rev Dis Primers 2020;6:90. Marcantonio ER, N Engl J Med 2017;377:1456–66.'),
    dict(id='support', title='Support and prevent', clips=[
        ('7a', 'Support the person: glasses and hearing aids, drinks, sleep, mobility, and familiar faces.'),
        ('7b', 'Delivered together, measures like these can prevent around four in ten new cases in hospital.'),
        ('7c', 'Avoid routine sedatives, and explain what is happening to the patient and family.'),
    ], src='Burton JK et al., Cochrane Database Syst Rev 2021;CD013307 (multicomponent care: new delirium 10.5% vs 18.4%, RR 0.57, 95% CI 0.46–0.71; 14 studies, 3,693 participants; moderate certainty). Burry L et al., Cochrane Database Syst Rev 2018;CD005594 (antipsychotics).'),
    dict(id='summary', title='Summary', clips=[
        ('8a', 'Think delirium.'),
        ('8b', 'Test with the {4AT}.'),
        ('8c', 'Act on the result.'),
    ], src='The 4AT is free to use: www.the4AT.com.'),
]
IPA = {'4AT': 'fˌɔːɹ ˌeɪ tˈiː', 'AMT4': 'ˌeɪ ˌɛm tˌiː fˈɔː'}
CAPTION = {'4AT': '4AT', 'AMT4': 'AMT4'}
