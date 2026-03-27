from sqlalchemy import Column, Integer, String
from geoalchemy2 import Geometry
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

class points_Base(DeclarativeBase):
    pass

#定义ORM类型PointTable
class PointTable(points_Base):
    __tablename__ = "points2"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    # 使用GepAlchemy2的Geometry类型
    location: Mapped[Geometry] = mapped_column(Geometry(geometry_type='POINT', srid=4326))