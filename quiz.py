import sqlite3

conn = sqlite3.connect("quiz.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS Users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    score INTEGER DEFAULT 0
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    option1 TEXT,
    option2 TEXT,
    option3 TEXT,
    option4 TEXT,
    answer INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS UserAnswers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    question_id INTEGER,
    selected_option INTEGER,
    correct INTEGER
)
""")

conn.commit()


sample_questions = [
    
    ("Python'un kurucusu kimdir?", "Guido van Rossum", "Elon Musk", "Bill Gates", "Mark Zuckerberg", 1),
    ("İlk programlanabilir bilgisayar hangisidir?", "ENIAC", "UNIVAC", "Altair 8800", "IBM PC", 1),
    ("Python'da 'list' veri tipi hangisidir?", "Değiştirilebilir", "Değiştirilemez", "Sabit", "Hiçbiri", 1),
    ("HTML hangi amaçla kullanılır?", "Web sayfası yapısı", "Veri analizi", "Oyun geliştirme", "Sunucu yönetimi", 1),
    ("İlk bilgisayar virüsü hangi yıl ortaya çıktı?", "1986", "1990", "1982", "1984", 1),
    ("Almanya’nın yeniden birleşmesi hangi yıl gerçekleşti?", "1990", "1989", "1991", "1992", 1),
    ("Fransız Devrimi hangi yılda başladı?", "1789", "1776", "1804", "1799", 1),
    ("Magna Carta hangi yıl imzalanmıştır?", "1215", "1315", "1415", "1515", 1),
    ("İkinci Dünya Savaşı kaç yılında bitti?", "1945", "1944", "1946", "1943", 1),
    ("Soğuk Savaş hangi yıllar arasında sürdü?", "1947-1991", "1939-1945", "1950-1989", "1945-1990", 1),

    ("Kanuni Sultan Süleyman hangi yıl tahta çıkmıştır?", "1520", "1512", "1530", "1540", 1),
    ("İstanbul'un fethi hangi yıl gerçekleşti?", "1453", "1450", "1460", "1470", 1),
    ("Osmanlı’da ilk anayasa hangi yılda ilan edildi?", "1876", "1860", "1881", "1856", 1),
    ("Osmanlı Padişahı II. Mehmet’in lakabı nedir?", "Fatih", "Yavuz", "Sultan", "Kanuni", 1),
    ("Osmanlı Devleti hangi yıl resmen sona erdi?", "1922", "1918", "1923", "1920", 1),
    ("İslam’ın beş şartından biri hangisidir?", "Namaz", "Oruç", "Zekat", "Hepsi", 4),
    ("Hristiyanlıkta Noel hangi olayı kutlar?", "İsa'nın doğumu", "İsa'nın vaftizi", "İsa'nın çarmıha gerilişi", "İsa'nın mucizeleri", 1),
    ("Budizm’in kurucusu kimdir?", "Buda", "Confucius", "Laozi", "Krishna", 1),
    ("Tevrat hangi dine aittir?", "Yahudilik", "Hristiyanlık", "İslam", "Hinduizm", 1),
    ("Kuran’da kaç sure vardır?", "114", "120", "99", "105", 1),
    ("İtalyan mutfağının ünlü hamur yemeği nedir?", "Pizza", "Sushi", "Tacos", "Paella", 1),
    ("Türkiye'nin geleneksel içeceği boza hangi tahıldan yapılır?", "Arpa", "Buğday", "Mısır", "Çavdar", 1),
    ("Fransız mutfağının ünlü tatlısı hangisidir?", "Crème brûlée", "Tiramisu", "Baklava", "Cheesecake", 1),
    ("Sushi hangi ülkenin mutfağıdır?", "Japonya", "Çin", "Kore", "Tayland", 1),
    ("Meksika mutfağının temel yemeği hangisidir?", "Tacos", "Pizza", "Sushi", "Kebap", 1),
    ("‘Thriller’ albümünü hangi sanatçı çıkarmıştır?", "Michael Jackson", "Elvis Presley", "Madonna", "Prince", 1),
    ("Beatles grubunun efsanevi şarkısı hangisidir?", "Hey Jude", "Like a Rolling Stone", "Imagine", "Bohemian Rhapsody", 1),
    ("Piano hangi aileye aittir?", "Tuşlu çalgılar", "Yaylı çalgılar", "Üflemeli çalgılar", "Vurmalı çalgılar", 1),
    ("Rock müzik hangi ülkede doğmuştur?", "ABD", "İngiltere", "Almanya", "Fransa", 1),
    ("‘Shape of You’ şarkısı hangi sanatçıya aittir?", "Ed Sheeran", "Justin Bieber", "Bruno Mars", "Shawn Mendes", 1), 

    ("‘Stranger Things’ dizisinin başrolü kimdir?", "Eleven", "Nancy", "Steve", "Mike", 1),
    ("‘The Crown’ hangi ülkenin kraliyet ailesini konu alır?", "İngiltere", "Fransa", "İspanya", "İsveç", 1),
    ("‘Money Heist’ dizisi hangi ülkede geçer?", "İspanya", "İtalya", "ABD", "Fransa", 1),
    ("‘Dark’ dizisi hangi ülkede geçer?", "Almanya", "ABD", "İngiltere", "Hollanda", 1),
    ("‘Bridgerton’ dizisi hangi dönemi anlatır?", "Regency dönemi", "Victoria dönemi", "Orta Çağ", "Modern zaman", 1),

    ("SpaceX ve Tesla CEO'su kimdir?", "Elon Musk", "Jeff Bezos", "Bill Gates", "Mark Zuckerberg", 1),
    ("Oscar ödüllü Türk yönetmen kimdir?", "Nuri Bilge Ceylan", "Ferzan Özpetek", "Yılmaz Erdoğan", "Zeki Demirkubuz", 1),
    ("Dünyaca ünlü şef Gordon Ramsay hangi ülkedendir?", "İngiltere", "ABD", "Fransa", "İtalya", 1),
    ("Lady Gaga hangi alanda ünlüdür?", "Müzik", "Sinema", "Spor", "Moda", 1),
    ("Cristiano Ronaldo hangi spor dalında ünlüdür?", "Futbol", "Basketbol", "Tenis", "Yüzme", 1),

    ("Telefonu icat eden kişi kimdir?", "Alexander Graham Bell", "Thomas Edison", "Nikola Tesla", "Guglielmo Marconi", 1),
    ("Ampulü icat eden kişi kimdir?", "Thomas Edison", "Nikola Tesla", "James Watt", "Benjamin Franklin", 1),
    ("İnternetin temellerini atan kişi kimdir?", "Tim Berners-Lee", "Bill Gates", "Steve Jobs", "Mark Zuckerberg", 1),
    ("Uçak hangi yıl icat edildi?", "1903", "1910", "1890", "1920", 1),
    ("Buzdolabı icadı hangi yüzyılda gerçekleşti?", "19. yüzyıl", "18. yüzyıl", "20. yüzyıl", "17. yüzyıl", 1),

    ("Dünya'nın en büyük çölü hangisidir?", "Sahara", "Gobi", "Kalahari", "Arabistan", 1),
    ("Ay’a ilk ayak basan astronot kimdir?", "Neil Armstrong", "Buzz Aldrin", "Yuri Gagarin", "Michael Collins", 1),
    ("Küresel ısınma hangi gazla daha çok ilgilidir?", "CO2", "O2", "N2", "CH4", 1),
    ("Elektrik akımını ölçen alet nedir?", "Ampermetre", "Voltmeter", "Ohmmetre", "Termometre", 1),
    ("Dünyanın en yüksek dağı hangisidir?", "Everest", "K2", "Kangchenjunga", "Lhotse", 1),
    ("Meşrutiyet hangi ülkede ilan edildi?", "Osmanlı", "Fransa", "İngiltere", "Rusya", 1),
    ("Hinduizm’in kutsal kitabı hangisidir?", "Veda", "Tevrat", "Kuran", "İncil", 1),
    ("Mısır piramitleri hangi amaçla yapılmıştır?", "Mezar", "Tapınak", "Ev", "Depo", 1),
    ("Rönesans hangi ülkede başlamıştır?", "İtalya", "Fransa", "İngiltere", "İspanya", 1),
    ("En çok konuşulan dil hangisidir?", "Çince", "İngilizce", "İspanyolca", "Hintçe", 1)
]

cursor.execute("SELECT COUNT(*) FROM Questions")
if cursor.fetchone()[0] == 0:
    for q in sample_questions:
        cursor.execute("""
        INSERT INTO Questions (question, option1, option2, option3, option4, answer)
        VALUES (?, ?, ?, ?, ?, ?)""", q)

conn.commit()
conn.close()
