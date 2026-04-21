from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import func
from datetime import date

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///szkola.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Tabela nauczycieli z danymi personalnymi i warunkami pracy
class Nauczyciel(db.Model):
    __tablename__ = 'nauczyciele'
    id_nauczyciela = db.Column(db.Integer, primary_key=True)
    imie = db.Column(db.String(50), nullable=False)
    nazwisko = db.Column(db.String(50), nullable=False)
    prowadzone_przedmioty = db.Column(db.String(200))
    opis = db.Column(db.Text)
    ocena_nauczyciela = db.Column(db.Float)
    numer_telefonu = db.Column(db.String(20))
    stawka = db.Column(db.Integer)
    waluta = db.Column(db.String(10))
    email = db.Column(db.String(100))

# Tabela studentów
class Student(db.Model):
    __tablename__ = 'studenci'
    id_studenta = db.Column(db.Integer, primary_key=True)
    imie = db.Column(db.String(50), nullable=False)
    nazwisko = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(100))

# Słownik dostępnych przedmiotów
class Przedmiot(db.Model):
    __tablename__ = 'lista_przedmiotow'
    id = db.Column(db.Integer, primary_key=True)
    nazwa_przedmiotu = db.Column(db.String(50), nullable=False)

# Tabela asocjacyjna lekcji łącząca nauczyciela, studenta i przedmiot
class Lekcja(db.Model):
    __tablename__ = 'lekcje'
    id_lekcji = db.Column(db.Integer, primary_key=True)
    id_nauczyciela = db.Column(db.Integer, db.ForeignKey('nauczyciele.id_nauczyciela'))
    id_studenta = db.Column(db.Integer, db.ForeignKey('studenci.id_studenta'))
    id_przedmiotu = db.Column(db.Integer, db.ForeignKey('lista_przedmiotow.id'))
    data_lekcji = db.Column(db.Date, nullable=False)

    nauczyciel = db.relationship('Nauczyciel', backref='lekcje')
    student = db.relationship('Student', backref='lekcje')
    przedmiot = db.relationship('Przedmiot', backref='lekcje')

# Tabela dostępności czasowej nauczycieli
class Kalendarz(db.Model):
    __tablename__ = 'kalendarz_nauczycieli'
    id = db.Column(db.Integer, primary_key=True)
    id_nauczyciela = db.Column(db.Integer, db.ForeignKey('nauczyciele.id_nauczyciela'))
    dostepny_od = db.Column(db.String(50))
    dostepny_do = db.Column(db.String(50))

def populate_data():
    db.create_all()
    if Nauczyciel.query.first():
        return

    # 5 nauczycieli z różnymi przedmiotami
    n1 = Nauczyciel(imie='Jan', nazwisko='Kowalski', prowadzone_przedmioty='matematyka, fizyka', opis='x', ocena_nauczyciela=4.5, numer_telefonu='111', stawka=100, waluta='PLN', email='j1@x.com')
    n2 = Nauczyciel(imie='Anna', nazwisko='Nowak', prowadzone_przedmioty='matematyka', opis='x', ocena_nauczyciela=4.8, numer_telefonu='222', stawka=120, waluta='PLN', email='a1@x.com')
    n3 = Nauczyciel(imie='Piotr', nazwisko='Zabawa', prowadzone_przedmioty='fizyka, chemia', opis='x', ocena_nauczyciela=4.0, numer_telefonu='333', stawka=90, waluta='PLN', email='p1@x.com')
    n4 = Nauczyciel(imie='Maria', nazwisko='Wiśniewska', prowadzone_przedmioty='biologia, historia', opis='x', ocena_nauczyciela=5.0, numer_telefonu='444', stawka=150, waluta='PLN', email='m1@x.com')
    n5 = Nauczyciel(imie='Tomasz', nazwisko='Lewandowski', prowadzone_przedmioty='matematyka, chemia', opis='x', ocena_nauczyciela=4.2, numer_telefonu='555', stawka=110, waluta='PLN', email='t1@x.com')
    db.session.add_all([n1, n2, n3, n4, n5])

    # 3 studentów
    s1 = Student(imie='Kamil', nazwisko='A', email='s1@x.com')
    s2 = Student(imie='Zofia', nazwisko='B', email='s2@x.com')
    s3 = Student(imie='Adam', nazwisko='C', email='s3@x.com')
    db.session.add_all([s1, s2, s3])

    # 5 przedmiotów
    p1 = Przedmiot(nazwa_przedmiotu='matematyka')
    p2 = Przedmiot(nazwa_przedmiotu='fizyka')
    p3 = Przedmiot(nazwa_przedmiotu='chemia')
    p4 = Przedmiot(nazwa_przedmiotu='biologia')
    p5 = Przedmiot(nazwa_przedmiotu='historia')
    db.session.add_all([p1, p2, p3, p4, p5])
    db.session.commit()

    # 3 różne grafiki pracy nauczycieli
    k1 = Kalendarz(id_nauczyciela=n1.id_nauczyciela, dostepny_od='dni powszednie 9:00', dostepny_do='17:00')
    k2 = Kalendarz(id_nauczyciela=n2.id_nauczyciela, dostepny_od='dni powszednie 8:00', dostepny_do='16:00')
    k3 = Kalendarz(id_nauczyciela=n5.id_nauczyciela, dostepny_od='weekendy 8:00', dostepny_do='13:00')
    db.session.add_all([k1, k2, k3])

    # 15 lekcji z udziałem wszystkich nauczycieli i studentów
    # 2026-04-01 to środa, 2026-04-04 to sobota, 2026-04-06 to poniedziałek
    lessons = [
        Lekcja(id_nauczyciela=1, id_studenta=1, id_przedmiotu=1, data_lekcji=date(2026, 4, 1)),
        Lekcja(id_nauczyciela=1, id_studenta=2, id_przedmiotu=1, data_lekcji=date(2026, 4, 1)),
        Lekcja(id_nauczyciela=1, id_studenta=1, id_przedmiotu=1, data_lekcji=date(2026, 4, 1)),
        Lekcja(id_nauczyciela=2, id_studenta=1, id_przedmiotu=1, data_lekcji=date(2026, 4, 6)),
        Lekcja(id_nauczyciela=2, id_studenta=2, id_przedmiotu=1, data_lekcji=date(2026, 4, 6)),
        Lekcja(id_nauczyciela=5, id_studenta=3, id_przedmiotu=1, data_lekcji=date(2026, 4, 4)),
        Lekcja(id_nauczyciela=5, id_studenta=3, id_przedmiotu=1, data_lekcji=date(2026, 4, 11)),
        Lekcja(id_nauczyciela=3, id_studenta=1, id_przedmiotu=2, data_lekcji=date(2026, 4, 6)),
        Lekcja(id_nauczyciela=3, id_studenta=2, id_przedmiotu=3, data_lekcji=date(2026, 4, 6)),
        Lekcja(id_nauczyciela=4, id_studenta=1, id_przedmiotu=4, data_lekcji=date(2026, 4, 6)),
        Lekcja(id_nauczyciela=4, id_studenta=2, id_przedmiotu=5, data_lekcji=date(2026, 4, 6)),
        Lekcja(id_nauczyciela=3, id_studenta=1, id_przedmiotu=2, data_lekcji=date(2026, 4, 6)),
        Lekcja(id_nauczyciela=4, id_studenta=2, id_przedmiotu=4, data_lekcji=date(2026, 4, 6)),
        Lekcja(id_nauczyciela=5, id_studenta=3, id_przedmiotu=2, data_lekcji=date(2026, 4, 4)),
        Lekcja(id_nauczyciela=5, id_studenta=3, id_przedmiotu=3, data_lekcji=date(2026, 4, 11))
    ]
    db.session.add_all(lessons)
    db.session.commit()

def run_queries():
    print("\n--- F1: Liczba studentów z lekcjami w dni powszednie ---")
    # Dni powszednie: poniedziałek(1) - czwartek(4); piątek(5) traktowany jako weekend
    f1 = db.session.query(Lekcja.id_studenta).filter(func.strftime('%w', Lekcja.data_lekcji).in_(['1','2','3','4'])).distinct().count()
    print(f"Wynik: {f1}")

    print("\n--- F2: Liczba nauczycieli z lekcjami w weekendy ---")
    # Weekend: piątek(5), sobota(6), niedziela(0)
    f2 = db.session.query(Lekcja.id_nauczyciela).filter(func.strftime('%w', Lekcja.data_lekcji).in_(['0','5','6'])).distinct().count()
    print(f"Wynik: {f2}")

    print("\n--- F3: Student z największą liczbą lekcji ---")
    f3_id = db.session.query(Lekcja.id_studenta).group_by(Lekcja.id_studenta).order_by(func.count(Lekcja.id_lekcji).desc()).first()[0]
    f3_student = db.session.get(Student, f3_id)
    print(f"Wynik: {f3_student.id_studenta}, {f3_student.imie} {f3_student.nazwisko}, {f3_student.email}")

    print("\n--- F4: Najczęściej umawiany przedmiot ---")
    f4 = db.session.query(Przedmiot.nazwa_przedmiotu, func.count(Lekcja.id_lekcji)).join(Lekcja).group_by(Przedmiot.id).order_by(func.count(Lekcja.id_lekcji).desc()).first()
    print(f"Wynik: {f4[0]} (liczba lekcji: {f4[1]})")

    print("\n--- F5: Liczba lekcji z matematyki ---")
    f5 = db.session.query(Lekcja).join(Przedmiot).filter(Przedmiot.nazwa_przedmiotu == 'matematyka').count()
    print(f"Wynik: {f5}")

    print("\n--- F6: Liczba lekcji w środę ---")
    # strftime('%w') zwraca 3 dla środy
    f6 = db.session.query(Lekcja).filter(func.strftime('%w', Lekcja.data_lekcji) == '3').count()
    print(f"Wynik: {f6}")

    print("\n--- F7: Lekcje wybranego nauczyciela w podanym dniu ---")
    target_date = date(2026, 4, 1)
    target_teacher = 1
    f7_list = Lekcja.query.filter_by(id_nauczyciela=target_teacher, data_lekcji=target_date).all()
    print(f"Lista:")
    for l in f7_list:
        print(f" Lekcja ID: {l.id_lekcji}, Student ID: {l.id_studenta}, Przedmiot ID: {l.id_przedmiotu}")
    print(f"Wynik (suma): {len(f7_list)}")

if __name__ == '__main__':
    with app.app_context():
        populate_data()
        run_queries()
