import sqlalchemy
import json
import sqlalchemy as sq
from sqlalchemy import Subquery
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()


class Publisher(Base):
    __tablename__ = "publisher"

    id = sq.Column(sq.Integer, primary_key=True)
    name = sq.Column(sq.String(length=40), unique=True)


class Book(Base):
    __tablename__ = "book"

    id = sq.Column(sq.Integer, primary_key=True)
    title = sq.Column(sq.String(length=40), unique=True)
    id_publisher = sq.Column(sq.Integer, sq.ForeignKey("publisher.id"), nullable=False)

    publisher = relationship(Publisher, backref="books")

    def __str__(self):
        return f'{str(self.id)} - {self.title} - {self.id_publisher}'

class Shop(Base):
    __tablename__ = "shop"

    id = sq.Column(sq.Integer, primary_key=True)
    name = sq.Column(sq.String(length=40), unique=True)

    def __str__(self):
        return f'{str(self.id)} - {self.name}'


class Stock(Base):
    __tablename__ = "stock"

    id = sq.Column(sq.Integer, primary_key=True)
    id_book = sq.Column(sq.Integer, sq.ForeignKey("book.id"), nullable=False)
    id_shop = sq.Column(sq.Integer, sq.ForeignKey("shop.id"), nullable=False)
    count = sq.Column(sq.Integer, nullable=False)

    book = relationship(Book, backref="stocks")
    shop = relationship(Shop, backref="stocks")

    def __str__(self):
        return f'{self.id_shop} - {self.count} - {self.id_book}  - {self.id}'

class Sale(Base):
    __tablename__ = "sale"

    id = sq.Column(sq.Integer, primary_key=True)
    price = sq.Column(sq.Float, nullable=False)
    date_sale = sq.Column(sq.DateTime, nullable=False)
    id_stock = sq.Column(sq.Integer, sq.ForeignKey("stock.id"), nullable=False)
    count = sq.Column(sq.Integer, nullable=False)

    stock = relationship(Stock, backref="sales")

    def __str__(self):
        return f'{self.price} - {self.count} - {self.date_sale}'

def __str__(self):
    return f'{str(self.id)} - {self.name}'

def create_tables(engine): # Создаём все Таблицы
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)

passw = input("Введите пароль пользователя:")
DSN = f"postgresql://postgres:{passw}@localhost:5432/bookshops"
engine = sqlalchemy.create_engine(DSN)
print('Соединение успешно!')
create_tables(engine)


Session = sessionmaker(bind=engine)
session = Session()

with open("tests_data.json") as f:
    data = json.load(f)
for zhach in data:
    print(zhach)
    if zhach["model"] == 'publisher':
        publisher = Publisher(name= zhach["fields"].get("name"))
        session.add(publisher)
        session.commit()  # фиксируем изменения
    if zhach["model"] == 'book':
        book  = Book(title = zhach["fields"].get("title"), id_publisher = zhach["fields"].get("id_publisher") )
        session.add(book)
        session.commit()  # фиксируем изменения
    if zhach["model"] == 'shop':
        shop = Shop(name=zhach["fields"].get("name"))
        session.add(shop)
        session.commit()  # фиксируем изменения
    if zhach["model"] == 'stock':
        stock  = Stock(id_book=zhach["fields"].get("id_book"), id_shop=zhach["fields"].get("id_shop"),
                       count=zhach["fields"].get("count"))
        session.add(stock)
        session.commit()  # фиксируем изменения
    if zhach["model"] == 'sale':
        sale = Sale(
        price=zhach["fields"].get("price"), date_sale=zhach["fields"].get("date_sale"),
         count=zhach["fields"].get("count"), id_stock=zhach["fields"].get("id_stock"))
        session.add(sale)
        session.commit()  # фиксируем изменения
publ = input("Введите id писателя от 1 до 4:")
# result =  session.query(Book).where(Book.id_publisher == publ).all()
# for zach in result:
#     print(zach)

# subquer = session.query(Stock, Sale).join(Sale.stock).all()
# for zach in subquer:
#     print(zach[0].id, zach[1].price * zach[1].count, zach[1].date_sale)
#
# result =  session.query(Book, Stock, Shop).join(Stock.book).join(Stock.shop).filter(Book.id_publisher == publ).all()
# for zach in result:
#     print(zach[0].title, zach[2].name, zach[1].count)

subq = session.query(Stock, Sale).join(Sale.stock).subquery()

#     print(zach[0].id, zach[1].price * zach[1].count, zach[1].date_sale)

result =  session.query(Book, Stock, Shop).join(Stock.book).join(Stock.shop).join(subq, Stock.id == subq.c.id_stock).filter(Book.id_publisher == publ).all()
for zach in result:
    print(zach[0].title, zach[2].name, zach[1].count)



#

# for st in session.query(Book).join(Subq, Book.id == subq.c.id_book).Filter(Book.id_publisher == publ).all():
#     print(st)


session.close()
