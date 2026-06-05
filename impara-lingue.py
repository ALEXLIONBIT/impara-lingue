
from numpy import random
import sounddevice
import numpy
import speech_recognition
import scipy.io.wavfile as wav
from deep_translator import GoogleTranslator

print("ciao")






numero_segmenti_secondo = 44100

def registrazione_audio():

    # Struttura dati per il gioco di parole
# Organizzata per lingua -> difficoltà -> lista di 10 parole

    dizionario_parole = {
        'it': { # Italian
            'facile': ['cane', 'gatto', 'casa', 'sole', 'libro', 'acqua', 'fuoco', 'albero', 'fiore', 'luna'],
            'medio': ['puzzle', 'ponte', 'foresta', 'chitarra', 'specchio', 'razzo', 'pianeta', 'finestra', 'viaggio', 'isola'],
            'difficile': ['serendepity', 'ubiquo', 'cacofonia', 'effimero', 'labirinto', 'meticuloso', 'paradigma', 'eloquente', 'resiliente', 'enigmatico']
        },
        'en': { # English
            'facile': ['cat', 'dog', 'sun', 'car', 'tree', 'book', 'apple', 'water', 'fire', 'house'],
            'medio': ['puzzle', 'bridge', 'forest', 'guitar', 'mirror', 'rocket', 'planet', 'window', 'journey', 'island'],
            'difficile': ['serendipity', 'ubiquitous', 'cacophony', 'ephemeral', 'labyrinth', 'meticulous', 'paradigm', 'eloquent', 'resilient', 'enigmatic']
        },
        'es': { # Spanish
            'facile': ['gato', 'perro', 'sol', 'auto', 'árbol', 'libro', 'agua', 'fuego', 'casa', 'flor'],
            'medio': ['puente', 'bosque', 'guitarra', 'espejo', 'cohete', 'planeta', 'ventana', 'viaje', 'isla', 'enigma'],
            'difficile': ['idiosincrasia', 'efervescente', 'inefable', 'laberinto', 'meticuloso', 'paradigma', 'elocuente', 'resiliencia', 'paralelepípedo', 'ubicuidad']
        },
        'ru': { # Russian
            'facile': ['кот', 'дом', 'лес', 'вода', 'друг', 'небо', 'стол', 'окно', 'брат', 'мама'],
            'medio': ['гитара', 'зеркало', 'ракета', 'планета', 'дерево', 'собака', 'яблоко', 'мост', 'книга', 'солнце'],
            'difficile': ['достопримечательность', 'бескомпромиссный', 'предвзятость', 'лабиринт', 'парадигма', 'красноречивый', 'эфемерный', 'метаморфоза', 'вездесущий', 'человеконенавистничество']
        },
        'ja': { # Japanese
            'facile': ['ねこ', 'いぬ', 'みず', 'ひ', 'き', 'くるま', 'ほん', 'いえ', 'やま', 'そら'],
            'medio': ['ギター', 'パズル', 'かがみ', 'とけい', 'ロケット', 'ちきゅう', 'まど', 'りょこう', 'しま', 'もり'],
            'difficile': ['一期一会', '魑魅魍魎', '森羅万象', '唯我独尊', '支離滅裂', '複雑怪奇', '疑心暗鬼', '試行錯誤', '千載一遇', '絶体絶命']
        },
        'zh-cn': { # Chinese (Simplified)
            'facile': ['猫', '狗', '水', '火', '树', '车', '书', '家', '山', '天'],
            'medio': ['吉他', '谜题', '镜子', '火箭', '行星', '窗户', '旅行', '岛屿', '森林', '桥梁'],
            'difficile': ['魑魅魍魉', '莫名其妙', '刻舟求剑', '画蛇添足', '拔苗助长', '破釜沉舟', '滥竽充数', '望梅止渴', '掩耳盗铃', '狐假虎威']
        },
        'fr': { # French
            'facile': ['chat', 'chien', 'eau', 'feu', 'arbre', 'livre', 'maison', 'voiture', 'soleil', 'fleur'],
            'medio': ['voyage', 'guitare', 'miroir', 'pont', 'forêt', 'fenêtre', 'fusée', 'planète', 'puzzle', 'île'],
            'difficile': ['époustouflant', 'invraisemblable', 'labyrinthique', 'méticuleux', 'ubiquité', 'cacophonie', 'éphémère', 'inéluctable', 'paradigme', 'anticonstitutionnellement']
        },
        'de': { # German
            'facile': ['hund', 'katze', 'haus', 'auto', 'baum', 'buch', 'wasser', 'feuer', 'sonne', 'blume'],
            'medio': ['reise', 'brücke', 'wald', 'gitarre', 'spiegel', 'rakete', 'planet', 'fenster', 'insel', 'puzzle'],
            'difficile': ['schadenfreude', 'fingerspitzengefühl', 'unerschütterlich', 'labyrinthisch', 'unmissverständlich', 'paradigmenwechsel', 'augenscheinlich', 'allgegenwärtig', 'metaphorisch', 'eigentümlich']
        },
        'pt': { # Portuguese
            'facile': ['gato', 'cão', 'sol', 'carro', 'árvore', 'livro', 'água', 'fogo', 'casa', 'flor'],
            'medio': ['viaggio', 'ponte', 'foresta', 'chitarra', 'specchio', 'razzo', 'pianeta', 'finestra', 'isola', 'enigma'],
            'difficile': ['idiossincrasia', 'effimero', 'ubiquità', 'meticoloso', 'labirinto', 'paradigma', 'eloquente', 'resilienza', 'incostituzionalmente', 'otorrinolaringologista']
        },
        'ar': { # Arabic
            'facile': ['قطة', 'كلب', 'ماء', 'نار', 'شجرة', 'سيارة', 'كتاب', 'بيت', 'شمس', 'وردة'],
            'medio': ['رحلة', 'جسر', 'غابة', 'جيتار', 'مرآة', 'صاروخ', 'كوكب', 'نافذة', 'جزيرة', 'لغز'],
            'difficile': ['استراتيجية', 'ديمقراطية', 'بيروقراطية', 'طمأنينة', 'تكنولوجيا', 'فسيفساء', 'ميتافيزيقا', 'أيديولوجية', 'سيكولوجية', 'ديكتاتورية']
        },
        'hi': { # Hindi
            'facile': ['बिल्ली', 'कुत्ता', 'पानी', 'आग', 'पेड़', 'गाड़ी', 'किताब', 'घर', 'सूरज', 'फूल'],
            'medio': ['यात्रा', 'पुल', 'जंगल', 'गिटार', 'दर्पण', 'रॉकेट', 'ग्रह', 'खिड़की', 'द्वीप', 'पहेली'],
            'difficile': ['किंकर्तव्यविमूढ़', 'जिजीविषा', 'लौहपथगामिनी', 'अद्वितीय', 'यथार्थवाद', 'पुनर्जागरण', 'विश्वकोश', 'परोपकारी', 'सहिष्णुता', 'मृगतृष्णा']
        },
        'ko': { # Korean
            'facile': ['고양이', '개', '물', '불', '나무', '차', '책', '집', '해', '꽃'],
            'medio': ['여행', '다리', '숲', '기타', '거울', '로켓', '행성', '창문', '섬', '퍼즐'],
            'difficile': ['오리무중', '다다익선', '우왕좌왕', '전화위복', '동문서답', '유비무환', '십중팔구', '막상막하', '자포자기', '일석이조']
        },
        'tr': { # Turkish
            'facile': ['kedi', 'köpek', 'su', 'ateş', 'ağaç', 'araba', 'kitap', 'ev', 'güneş', 'çiçek'],
            'medio': ['yolculuk', 'köprü', 'orman', 'gitar', 'ayna', 'roket', 'gezegen', 'pencere', 'ada', 'bulmaca'],
            'difficile': ['afallamak', 'hüsnükuruntu', 'müştemilat', 'teferruat', 'vurdumduymaz', 'spekülasyon', 'halüsinasyon', 'entegrasyon', 'manipülasyon', 'muvaffakiyet']
        },
        'nl': { # Dutch
            'facile': ['kat', 'hond', 'zon', 'auto', 'boom', 'boek', 'water', 'vuur', 'huis', 'bloem'],
            'medio': ['reis', 'brug', 'bos', 'gitaar', 'spiegel', 'raket', 'planeet', 'raam', 'eiland', 'puzzel'],
            'difficile': ['onafhankelijkheid', 'verantwoordelijkheid', 'waarschijnlijkheid', 'rechtvaardigheid', 'labyrint', 'alomtegenwoordig', 'paradigma', 'veerkrachtig', 'welbespraakt', 'telegraafmaatschappij']
        },
        'pl': { # Polish
            'facile': ['kot', 'pies', 'dom', 'woda', 'ogień', 'słońce', 'auto', 'drzewo', 'książka', 'kwiat'],
            'medio': ['podróż', 'most', 'las', 'gitara', 'lustro', 'rakieta', 'planeta', 'okno', 'wyspa', 'puzzle'],
            'difficile': ['gżegżółka', 'chrząszcz', 'dżdżownica', 'wyindywidualizować', 'bezkompromisowy', 'wszechobecny', 'labirynt', 'paradygmat', 'elokwentny', 'skrupulatny']
        }
    }







    durata_registrazione = 5
    difficoltà = input("Scegli la difficoltà: facile, medio, difficile oppure totalmente casuale: (f/m/d/c) ")  
    lingua_scelta = input("Scegli la lingua: (en/es/ru/ja/zh-CN/fr/de/pt/ar/hi/ko/tr/nl/pl) ")
    if lingua_scelta == "zh-CN":
        lingua_scelta = "zh-cn" 
    if lingua_scelta == "" or lingua_scelta not in dizionario_parole.keys() or difficoltà not in ["f","m","d","c"]:
        print("Scegli una lingua valida o una difficoltà valida!!!!")
        return None     
    
    mappa_lingue = {
        "zh-CN": "zh-TW", "hi": "hi-IN", "ar": "ar-AE", "ja": "ja-JP",
        "ru": "ru-RU", "tr": "tr-TR", "de": "de-DE", "fr": "fr-FR",
        "es": "es-ES", "pt": "pt-PT", "nl": "nl-NL", "pl": "pl-PL", "en": "en-US"
    }
    codice_lingua_google = mappa_lingue.get(lingua_scelta, lingua_scelta)

    if difficoltà == "f":
        dizionario_parole = dizionario_parole[lingua_scelta]['facile']
        parola_da_pronunciare = random.choice(dizionario_parole)
        
        print("parola da pronunciare ", parola_da_pronunciare)
        input("Premi invio per avviare la registrazione...")
        print("Inizio registrazione...")
        registrazione = sounddevice.rec(frames=(durata_registrazione * numero_segmenti_secondo), samplerate=numero_segmenti_secondo, channels=1, dtype='int16')
        
        sounddevice.wait()
        print("Fine registrazione.")
        try:
            wav.write("registrazione.wav", numero_segmenti_secondo, registrazione)

            trascrittore = speech_recognition.Recognizer()



            with speech_recognition.AudioFile("registrazione.wav") as source:
                audio = trascrittore.record(source)




            trascrizione = trascrittore.recognize_google(audio, language=codice_lingua_google)
            print("Trascrizione:", trascrizione)

            if trascrizione == parola_da_pronunciare:
                print("Corretto!")
            else:
                print("Sbagliato")
                print("riprova")
        except speech_recognition.UnknownValueError:
            print("Non ho capito l'audio, riprova.")
        except speech_recognition.RequestError as e:
            print(f"Errore di servizio: {e}")
        except Exception as e:
            print(f"Si è verificato un errore: {e}")






    elif difficoltà == "m":
        dizionario_parole = dizionario_parole[lingua_scelta]['medio']
        parola_da_pronunciare = random.choice(dizionario_parole)
        
        print("parola da pronunciare ", parola_da_pronunciare)
        input("Premi invio per avviare la registrazione...")
        print("Inizio registrazione...")
        registrazione = sounddevice.rec(frames=(durata_registrazione * numero_segmenti_secondo), samplerate=numero_segmenti_secondo, channels=1, dtype='int16')

        sounddevice.wait()
        print("Fine registrazione.")
        try:
            wav.write("registrazione.wav", numero_segmenti_secondo, registrazione)

            trascrittore = speech_recognition.Recognizer()



            with speech_recognition.AudioFile("registrazione.wav") as source:
                audio = trascrittore.record(source)




            trascrizione = trascrittore.recognize_google(audio, language=codice_lingua_google)
            print("Trascrizione:", trascrizione)

            if trascrizione == parola_da_pronunciare:
                print("Corretto!")
            else:
                print("Sbagliato")
                print("riprova")
        except speech_recognition.UnknownValueError:
            print("Non ho capito l'audio, riprova.")
        except speech_recognition.RequestError as e:
            print(f"Errore di servizio: {e}")
        except Exception as e:
            print(f"Si è verificato un errore: {e}")
        
    elif difficoltà == "d":
        dizionario_parole = dizionario_parole[lingua_scelta]['difficile']
        parola_da_pronunciare = random.choice(dizionario_parole)
        
        print("parola da pronunciare ", parola_da_pronunciare)
        input("Premi invio per avviare la registrazione...")
        print("Inizio registrazione...")
        registrazione = sounddevice.rec(frames=(durata_registrazione * numero_segmenti_secondo), samplerate=numero_segmenti_secondo, channels=1, dtype='int16')
        
        sounddevice.wait()
        print("Fine registrazione.")
        try:
            wav.write("registrazione.wav", numero_segmenti_secondo, registrazione)

            trascrittore = speech_recognition.Recognizer()



            with speech_recognition.AudioFile("registrazione.wav") as source:
                audio = trascrittore.record(source)




            trascrizione = trascrittore.recognize_google(audio, language=codice_lingua_google)
            print("Trascrizione:", trascrizione)

            if trascrizione == parola_da_pronunciare:
                print("Corretto!")
            else:
                print("Sbagliato")
                print("riprova")
        except speech_recognition.UnknownValueError:
            print("Non ho capito l'audio, riprova.")
        except speech_recognition.RequestError as e:
            print(f"Errore di servizio: {e}")
        except Exception as e:
            print(f"Si è verificato un errore: {e}")
        
        
    elif difficoltà == "c":
        difficoltà = random.choice(["facile", "medio", "difficile"])
        dizionario_parole = dizionario_parole[lingua_scelta][difficoltà]
        parola_da_pronunciare = random.choice(dizionario_parole)
        
        print("parola da pronunciare ", parola_da_pronunciare)
        input("Premi invio per avviare la registrazione...")
        print("Inizio registrazione...")
        registrazione = sounddevice.rec(frames=(durata_registrazione * numero_segmenti_secondo), samplerate=numero_segmenti_secondo, channels=1, dtype='int16')

        sounddevice.wait()
        print("Fine registrazione.")
        try:
            wav.write("registrazione.wav", numero_segmenti_secondo, registrazione)

            trascrittore = speech_recognition.Recognizer()



            with speech_recognition.AudioFile("registrazione.wav") as source:
                audio = trascrittore.record(source)




            trascrizione = trascrittore.recognize_google(audio, language=codice_lingua_google)
            print("Trascrizione:", trascrizione)

            if trascrizione == parola_da_pronunciare:
                print("Corretto!")
            else:
                print("Sbagliato")
                print("riprova")
        except speech_recognition.UnknownValueError:
            print("Non ho capito l'audio, riprova.")
        except speech_recognition.RequestError as e:
            print(f"Errore di servizio: {e}")
        except Exception as e:
            print(f"Si è verificato un errore: {e}")



while True:
    registrazione_audio()