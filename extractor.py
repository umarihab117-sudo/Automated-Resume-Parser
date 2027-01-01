#extractor.py
import re
import spacy
import warnings
warnings.filterwarnings("ignore",category=FutureWarning)
nlp= spacy.load('en_core_web_trf')    
def extract(text):
    #name
    doc=nlp(text)
    n='no name'
    for name in doc.ents:
          if name.label_=='PERSON':
            n=name.text
            break
    #email
    email=re.findall(r'[\w.-]+@[\w.-]+\.\w+',text)
    #mobile
    ct=re.sub(r'(?<=\d)[\s().-]+(?=\d)','',text)
    mobile=re.findall(r'\b\d{10}\b',ct)
    #skills
    skill=["python","java","c","c++","sql","html","css","javascript","react","django"]
    s=[]
    for i in text.split():
        if i.lower() in skill and i not in s:
            s.append(i)
    #education
    edu=["B.E","B.Tech","B.Sc","BCA","M.E","M.Tech","MCA","MBA","Bachelor of Engineering","Bachelor of Science","Master of Computer Applications"]
    ed=[]
    for i in edu:
        if i.lower() in text.lower():
            if i not in ed:
                ed.append(i)
    return {
        'name':n,
        'email':email,
        'mobile':mobile,
        'skills':s,
        'education':ed
    }