from .database import make_engine
from .service import buyurtma_ber
from .schemas import BuyurtmaSorovi

engine = make_engine()

sorovlar = [
    BuyurtmaSorovi(
        mijoz_id=1,
        qatorlar=[
            {"mahsulot_id": 16, "soni": 3}
        ]
    ),
    BuyurtmaSorovi(
        mijoz_id=2,
        qatorlar=[
            {"mahsulot_id": 16, "soni": 2}
        ]
    ),
    BuyurtmaSorovi(
        mijoz_id=3,
        qatorlar=[
            {"mahsulot_id": 16, "soni": 2}
        ]
    )
]
try:
    for sorov in sorovlar:
        try:
            buyurtma = buyurtma_ber(engine, sorov)

            print(
                f"Mijoz ID: {sorov.mijoz_id} | "
                f"Buyurtma ID: {buyurtma.id} | "
                f"Summa: {buyurtma.umumiy_summa}"
            )

        except ValueError as xato:
            print(
                f"Mijoz ID: {sorov.mijoz_id} | "
                f"Xatolik: {xato}"
            )

finally:
    engine.dispose()