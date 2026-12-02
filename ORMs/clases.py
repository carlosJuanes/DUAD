from sqlalchemy import insert, select, and_, or_, update, bindparam, delete, func
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import relationship, Mapped, mapped_column
from db import engine
from sqlalchemy.orm import sessionmaker

session_local=sessionmaker(bind=engine)
Session=session_local()

class Base(DeclarativeBase):
    pass

class Users(Base):
    __tablename__="users"

    cars=relationship("Cars", back_populates="users")
    addresses=relationship("Addresses", back_populates="users")

    id:Mapped[int]=mapped_column(primary_key=True)
    full_name:Mapped[str]=mapped_column(String(50))
    email:Mapped[str]=mapped_column(String(50))

    def show_users_data(self, id):
        try:
            int_id=int(id)
            result=Session.get(Users, int_id)
            if not result:
                print(f"The user was not found")
                return
            for car in result.cars:
                print(f"USER'S CAR: \n"
                f"ID={car.id} \n."
                f"VIN_NUMBER={car.vin_number} \n."
                f"MAKE={car.make}. \n"
                f"MODEL={car.model}. \n"
                f"YEAR={car.year}.\n"
                f"USER_ID={car.user_id}. \n")

            for address in result.addresses:
                print(f"USER'S ADDRESS: \n"
                f"ID={address.id}. \n"
                f"ADDRESS={address.address}. \n"
                f"USER_ID={address.user_id}.\n")
                return True
        except Exception as e:
            print(f"Error getting the user data: {e}")
            return False
        




class Cars(Base):
    __tablename__="cars"

    users=relationship("Users", back_populates="cars")

    id:Mapped[int]=mapped_column(primary_key=True)
    vin_number:Mapped[str]=mapped_column(String(50))
    make:Mapped[str]=mapped_column(String(20))
    model:Mapped[str]=mapped_column(String(20))
    year:Mapped[int]
    user_id:Mapped[int]=mapped_column(ForeignKey('users.id'))

    def get_cars_without_user(self):
        try:
            stmt=select(Cars).where(Cars.user_id==None)
            with Session as session:
                cars=session.execute(stmt).scalars().all()
                for car in cars:
                    print(f"ID= {car.id} \n"
                          f"VIN NUMBER={car.vin_number} \n"
                          F"MAKE= {car.make} \n"
                          F"MODEL= {car.model} \n"
                          F"YEAR= {car.year} \n"
                          F"USER ID= {car.user_id} \n")
                return cars
        except Exception as e:
            print(f"Error getting the cars: {e}")
            return []

    def get_user_with_multiple_cars(self):
        try:
            stmt=select(Cars.user_id).group_by(Cars.user_id).having(func.count(Cars.id)>1)
            with Session as session:
                cars=session.execute(stmt).scalars().all()
                for car in cars:
                    user_stmt=select(Users).where(Users.id==car)
                    user=session.execute(user_stmt).scalar()
                    if user:
                        print(f"USER NAME= {user.full_name}")
                return cars
        except Exception as e:
            print(f"Error getting the cars: {e}")
            return[]


class Addresses(Base):
    __tablename__="addresses"

    users=relationship("Users", back_populates="addresses")

    id:Mapped[int]=mapped_column(primary_key=True)
    address:Mapped[str]=mapped_column(String(200), nullable=False)
    user_id:Mapped[int]=mapped_column(ForeignKey('users.id', ondelete=('CASCADE')))

    def get_address_with_street_word(self):
        try:
            stmt=select(Addresses).where(Addresses.address.like('%Street%'))
            with Session as session:
                street_address=session.execute(stmt).scalars().all()
                for street in street_address:
                    print(f"ADDRESS= {street.address}")
                return street_address
        except Exception as e:
            print(f"Error getting the addresses: {e}")
            return []