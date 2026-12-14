from faker import Faker
from clases import Users, Cars, Addresses
from db import engine
from sqlalchemy import select
from sqlalchemy.orm import sessionmaker
import random

car_data={
        "Toyota":["Camry", "Avalon", ],
        "Pontiac":["Gemini", "GTO", "Torrent", ],
        "Ford":["Explorer Sport", "F-Series Super Duty"],
        "Saab":["9-3"],
        "BMW":["Z4"],
        "Infiniti":["I"],
        "Hyundai":["Accent"],
        "Mazda":["626"],
        "Kia":["Soul"],
        "Jeep":["Liberty"],
        "Audi":["RS 4"],
        "Jaguar":["XK Series"],
        "Suzuki":["SJ 410"],
        "Lincoln":["LS"]
    }


session_local=sessionmaker(bind=engine)
Session=session_local()

fake=Faker()
with Session as session:
    for i in range(20):
        try:
            random_users=Users(full_name=fake.name(), email=fake.email())
            session.add(random_users)
        except Exception as e:
            print(f"Error inserting the users: {e}")
    session.commit()
    session.close()

with Session as session:
    users_list=select(Users)
    existing_users=session.execute(users_list).scalars().all()

with Session as session:
    for i in range(20):
        vin_number=fake.vin()
        make=random.choice(list(car_data.keys()))
        model=random.choice(car_data[make])
        year=random.randint(1950, 2020)
        user_ids=[u.id for u in existing_users]
        user_id_random=random.choice(user_ids+[None])
        try:
            random_cars=Cars(vin_number=vin_number, make=make, model=model, year=year, user_id=user_id_random)
            session.add(random_cars)
        except Exception as e:
            print(f"Error inserting the cars: {e}")
    session.commit()
    session.close()

with Session as session:
    for i in range(20):
        try:
            user_ids=[u.id for u in existing_users]
            random_address=Addresses(address=fake.address(), user_id=random.choice(user_ids))
            session.add(random_address)
        except Exception as e:
            print(f"Error inserting the address: {e}")
    session.commit()
    session.close()

