from sqlalchemy.orm import Mapped, mapped_column, relationship

from settings import Base


class User(Base):
    __tablename__ = "users"

    username: Mapped[str] = mapped_column(primary_key=True, index=True)
    password: Mapped[bytes]

    # tasks: Mapped[list["Task"]] = relationship(
    #     back_populates="user",
    # )


# class Position(Base):
#     __tablename__ = "positions"
#     position_id: Mapped[int] = mapped_column(primary_key=True)
#     position_name: Mapped[str] = mapped_column(unique=True)
#     users: Mapped[list["User"]] = relationship(
#         back_populates="position",
#     )
