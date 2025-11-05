from sqlmodel import Session, select
from models import City
from db import engine

def seed_data():
    with Session(engine) as session:
        count = session.exec(select(City)).first()
        if count:
            print("⚠️ La base contient déjà des villes, seed ignoré.")
            return

        cities = [
            # --- Grandes villes principales ---
            City(name_fr="Nouakchott", name_ar="نواكشوط", region="Nouakchott", population=1200000,
                 description_fr="Capitale et plus grande ville de Mauritanie, centre économique et politique.",
                 photo_url="/images/nouakchott.jpg", latitude=18.0735, longitude=-15.9582),

            City(name_fr="Nouadhibou", name_ar="نواذيبو", region="Dakhlet Nouadhibou", population=120000,
                 description_fr="Ville portuaire stratégique du nord, centre de la pêche et de l'industrie minière.",
                 photo_url="/images/nouadhibou.jpg", latitude=20.9280, longitude=-17.0347),

            City(name_fr="Kaédi", name_ar="كيدي", region="Gorgol", population=65000,
                 description_fr="Ville agricole au bord du fleuve Sénégal, capitale régionale du Gorgol.",
                 photo_url="/images/kaedi.jpg", latitude=16.1500, longitude=-13.5000),

            City(name_fr="Rosso", name_ar="روصو", region="Trarza", population=48000,
                 description_fr="Ville frontalière avec le Sénégal, centre commercial agricole important.",
                 photo_url="/images/rosso.jpg", latitude=16.5140, longitude=-15.8050),

            City(name_fr="Kiffa", name_ar="كيفه", region="Assaba", population=70000,
                 description_fr="Ville du centre de la Mauritanie, connue pour son artisanat et ses marchés.",
                 photo_url="/images/kiffa.jpg", latitude=16.6167, longitude=-11.4000),

            City(name_fr="Atar", name_ar="أطار", region="Adrar", population=30000,
                 description_fr="Ville touristique du désert, porte d'entrée vers le massif de l'Adrar.",
                 photo_url="/images/atar.jpg", latitude=20.5169, longitude=-13.0500),

            City(name_fr="Tidjikja", name_ar="تجكجة", region="Tagant", population=12000,
                 description_fr="Ville historique du Tagant, réputée pour son architecture traditionnelle.",
                 photo_url="/images/tidjikja.jpg", latitude=18.5569, longitude=-11.4278),

            City(name_fr="Zouerate", name_ar="الزويرات", region="Tiris Zemmour", population=45000,
                 description_fr="Ville minière du nord, centre d'extraction du fer.",
                 photo_url="/images/zouerate.jpg", latitude=22.7333, longitude=-12.4833),

            City(name_fr="Aleg", name_ar="ألاك", region="Brakna", population=27000,
                 description_fr="Ville située au cœur du Brakna, centre administratif et agricole.",
                 photo_url="/images/aleg.jpg", latitude=17.0560, longitude=-13.9090),

            City(name_fr="Néma", name_ar="النعمة", region="Hodh Ech Chargui", population=25000,
                 description_fr="Ville de l'est du pays, proche du Mali, centre de commerce sahélien.",
                 photo_url="/images/nema.jpg", latitude=16.6167, longitude=-7.2500),

            # --- Villes moyennes et villages historiques ---
            City(name_fr="Aioun el Atrouss", name_ar="العيون", region="Hodh El Gharbi", population=22000,
                 description_fr="Capitale régionale du Hodh El Gharbi, centre administratif et pastoral.",
                 photo_url="/images/aioun.jpg", latitude=16.6667, longitude=-9.6167),

            City(name_fr="Boutilimit", name_ar="بوتلميت", region="Trarza", population=18000,
                 description_fr="Ville historique connue pour ses érudits et écoles islamiques.",
                 photo_url="/images/boutilimit.jpg", latitude=17.5333, longitude=-14.6833),

            City(name_fr="Akjoujt", name_ar="أكجوجت", region="Inchiri", population=18000,
                 description_fr="Ville minière, capitale de la région de l’Inchiri.",
                 photo_url="/images/akjoujt.jpg", latitude=19.7500, longitude=-14.3833),

            City(name_fr="Chinguetti", name_ar="شنقيط", region="Adrar", population=5000,
                 description_fr="Ancienne cité caravanière et centre islamique historique classé à l’UNESCO.",
                 photo_url="/images/chinguetti.jpg", latitude=20.4333, longitude=-12.3667),

            City(name_fr="Ouadane", name_ar="وادان", region="Adrar", population=4000,
                 description_fr="Ville ancienne du désert, célèbre pour ses ruines et son histoire commerciale.",
                 photo_url="/images/ouadane.jpg", latitude=20.9333, longitude=-11.6167),

            City(name_fr="Tichitt", name_ar="تشيت", region="Tagant", population=3000,
                 description_fr="Vieille cité historique inscrite au patrimoine mondial de l’UNESCO.",
                 photo_url="/images/tichitt.jpg", latitude=18.4500, longitude=-9.5000),

            City(name_fr="Selibaby", name_ar="سيليبابي", region="Guidimakha", population=25000,
                 description_fr="Ville frontalière du sud, centre du commerce avec le Sénégal et le Mali.",
                 photo_url="/images/selibaby.jpg", latitude=15.1588, longitude=-12.1844),

     
            City(name_fr="Boghé", name_ar="بوغي", region="Brakna", population=30000,
                 description_fr="Ville située sur le fleuve Sénégal, connue pour ses marchés agricoles.",
                 photo_url="/images/boghe.jpg", latitude=16.5900, longitude=-14.2700),

            City(name_fr="Rkiz", name_ar="اركيز", region="Trarza", population=12000,
                 description_fr="Commune du Trarza proche du fleuve Sénégal, connue pour ses rizières.",
                 photo_url="/images/rkiz.jpg", latitude=16.9333, longitude=-14.4500),

            City(name_fr="Moudjéria", name_ar="مجيريا", region="Tagant", population=7000,
                 description_fr="Petite ville du Tagant, connue pour ses paysages de montagnes et d’oasis.",
                 photo_url="/images/moudjeria.jpg", latitude=17.2667, longitude=-12.0833),

            City(name_fr="Tékane", name_ar="تكانت", region="Trarza", population=8000,
                 description_fr="Village agricole du Trarza près du fleuve Sénégal.",
                 photo_url="/images/tekane.jpg", latitude=16.6000, longitude=-15.0000),

            City(name_fr="Djéwol", name_ar="دجول", region="Gorgol", population=8000,
                 description_fr="Village agricole du Gorgol proche de Kaédi, connu pour ses palmeraies.",
                 photo_url="/images/djewol.jpg", latitude=16.2000, longitude=-13.1833),

            City(name_fr="Guérou", name_ar="كرو", region="Assaba", population=15000,
                 description_fr="Ville importante de la région de l’Assaba.",
                 photo_url="/images/guerou.jpg", latitude=16.9667, longitude=-11.8667),

            City(name_fr="Tamchakett", name_ar="تمشكيط", region="Hodh El Gharbi", population=9000,
                 description_fr="Petite ville du Hodh El Gharbi.",
                 photo_url="/images/tamchakett.jpg", latitude=16.6167, longitude=-9.8333),

            # --- Petites localités rurales et désertiques ---
            City(name_fr="Ould Yengé", name_ar="ولد ينجه", region="Guidimakha", population=7000,
                 description_fr="Village rural du Guidimakha, proche du Mali.",
                 photo_url="/images/ould_yenge.jpg", latitude=15.3333, longitude=-12.3167),

            City(name_fr="Daffor", name_ar="دافور", region="Guidimakha", population=6000,
                 description_fr="Village paisible du Guidimakha, connu pour son agriculture et sa proximité du fleuve.",
                 photo_url="/images/daffor.jpg", latitude=15.2500, longitude=-12.1500),

            City(name_fr="Bassikounou", name_ar="باسكنو", region="Hodh Ech Chargui", population=8000,
                 description_fr="Ville proche de la frontière malienne, connue pour ses marchés sahéliens.",
                 photo_url="/images/bassikounou.jpg", latitude=15.9333, longitude=-7.2333),

            City(name_fr="Timbedra", name_ar="تمبدغة", region="Hodh Ech Chargui", population=13000,
                 description_fr="Ville agricole du Hodh, carrefour entre plusieurs routes sahéliennes.",
                 photo_url="/images/timbedra.jpg", latitude=16.2500, longitude=-8.1667),

            City(name_fr="Nbeika", name_ar="انبيكة", region="Tagant", population=4000,
                 description_fr="Petit village du Tagant dans une vallée oasienne.",
                 photo_url="/images/nbeika.jpg", latitude=18.1333, longitude=-11.1000),

            City(name_fr="Kankossa", name_ar="كنكوصة", region="Assaba", population=10000,
                 description_fr="Ville du sud de l’Assaba, connue pour son agriculture.",
                 photo_url="/images/kankossa.jpg", latitude=16.0000, longitude=-12.4833),

            City(name_fr="Fderik", name_ar="فديرك", region="Tiris Zemmour", population=12000,
                 description_fr="Ville minière proche de Zouerate.",
                 photo_url="/images/fderik.jpg", latitude=22.6833, longitude=-12.7000),

            City(name_fr="Aoujeft", name_ar="أوجفت", region="Adrar", population=6000,
                 description_fr="Petite oasis du massif de l’Adrar.",
                 photo_url="/images/aoujeft.jpg", latitude=20.9167, longitude=-13.0667),

            City(name_fr="Terjit", name_ar="تيرجيت", region="Adrar", population=3000,
                 description_fr="Village oasis célèbre pour ses sources et son tourisme écologique.",
                 photo_url="/images/terjit.jpg", latitude=20.4400, longitude=-13.0500),

                 City(
    name_fr="Oualata",
    name_ar="والات",
    region="Hodh Ech Chargui",
    population=6000,
    description_fr="Ancienne cité caravanière et centre islamique historique, inscrite au patrimoine mondial de l’UNESCO.",
    photo_url="/images/oualata.jpg",
    latitude=17.2833,
    longitude=-7.0167
),

        ]

        for city in cities:
            session.add(city)
        session.commit()
        print("✅ Seed des villes terminé.")

