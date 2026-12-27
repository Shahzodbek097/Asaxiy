from sqlmodel import Session, select
from .database import make_engine
from .crud import (
    mahsulot_yaratish, mahsulot_olish,
    mahsulot_yangilash, mahsulot_ochirish, mahsulotlar_royxati,
)
from .schemas import MahsulotKirish, MahsulotYangilash
from .models import Kategoriya, Mahsulot

engine = make_engine()

with Session(engine) as session:
    sorov = select(Kategoriya).where(Kategoriya.nomi == "Daftarlar")
    # sorov = select(Mahsulot).where(Mahsulot.nomi == "sinov qalam")
    kategoriya = session.exec(sorov).first()
    mahsulot = mahsulot_yaratish(session, MahsulotKirish(
        kategoriya_id=kategoriya.id,
        nomi="Uy vazifasi daftari",
        tavsifi="Vazifa uchun",
        narxi=10000,
        ombor_qoldigi=5,
    ))
    print("CREATE:", mahsulot.id, mahsulot.narxi)
    print("READ:", mahsulot_olish(session, mahsulot.id).nomi)
    print("LIST:", len(mahsulotlar_royxati(session, kategoriya.id)))
    # yangisi = mahsulot_yangilash(
    #     session, mahsulot.id, MahsulotYangilash(narxi=20000)
    # )
    # print("UPDATE:", yangisi.nomi, yangisi.narxi)
    # mahsulot_ochirish(session, mahsulot.id)
    # print("DELETE:", len(mahsulotlar_royxati(session, mahsulot.id)))
engine.dispose()
