from sqlalchemy import create_engine , Column, INTEGER, String , Float
from sqlalchemy.orm import declarative_base, session , sessionmaker

engine = create_engine('sqlite:///Movies_IMDB.db', echo=False)
engine.connect()

Base = declarative_base()

class movie_info(Base):
    __tablename__ = 'movie_info'
    id = Column(INTEGER, primary_key=True)
    title = Column(String, nullable=False)
    country = Column(String)
    rate = Column(Float)
#---------------------------------------
class actor_info(Base):
    __tablename__ = 'actor_info'
    id = Column(INTEGER, primary_key=True)
    fullname = Column(String)
    age = Column(INTEGER)
    awards = Column(INTEGER)

# obj3 = actor_info(fullname = 'herypater',age = 18, awards = 5)
#---------------------------------------
Base.metadata.create_all(engine)

#----------------------------------------
st = sessionmaker(bind=engine)
sessionLocal = st()

# obj1 = movie_info(title = 'kill bill',country = 'GER', rate = 4.6)
# obj2 = movie_info(title = 'Fight club',country = 'DEN', rate = 7.9)
# sessionLocal.add_all([obj1, obj2, obj3])
# sessionLocal.commit()

# movie_obj = sessionLocal.query(movie_info).filter_by(title = 'inception').first()
# print(movie_obj)
# print('-' * 30)
# print(movie_obj.title)
# print(movie_obj.country)
# print(movie_obj.rate)

# movie_obj = sessionLocal.query(movie_info).filter_by(country = 'USA').all()
# print(movie_obj)
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print('-' * 30)

# movie_obj = sessionLocal.query(movie_info).filter(movie_info.rate > 5.5).all()
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print('-' * 30)

# movie_obj = sessionLocal.query(movie_info).filter(movie_info.title.like('k%')).all()
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print('-' * 30)

# movie_obj = sessionLocal.query(movie_info).filter(movie_info.country.like('%r%')).all()
# for item in movie_obj:
#     print(item.title)
#     print(item.country)
#     print(item.rate)
#     print('-' * 30)

# movie_obj = sessionLocal.query(movie_info).filter_by(title='inception').first()
# if movie_obj != None:
#     movie_obj.rate = 8.0
#     movie_obj.country = 'IRI'
#     sessionLocal.commit()

movie_obj = sessionLocal.query(movie_info).filter_by(title='inception').first()
if movie_obj != None:
    sessionLocal.delete(movie_obj)
    sessionLocal.commit()

#---------------------------------
class Student(Base):
    __tablename__ = 'Student'

    id = Column(INTEGER, primary_key=True)
    name = Column(String)
    score = Column(Float)

#---------------------------------------
Base.metadata.create_all(engine)

#----------------------------------------
st = sessionmaker(bind=engine)
sessionLocal = st()

# obj1 = Student(name='Ali', score=18.5)
# obj2 = Student(name='Reza', score=14.75)
# obj3 = Student(name='Ava', score=17)
# obj4 = Student(name='Ava', score=17)
# obj5 = Student(name='Ava', score=17)
# obj6 = Student(name='Ava', score=17)
# sessionLocal.add_all([obj1, obj2, obj3, obj4, obj5, obj6])
# sessionLocal.commit()

# student_obj = sessionLocal.query(Student).all()
# for item in student_obj:
#     print(item.id)
#     print(item.name)
#     print(item.score)
#     print('-' * 30)

# student_obj = sessionLocal.query(Student).filter_by(id=5).first()
# if student_obj != None:
#     student_obj.name = 'MohammadReza'
#     student_obj.score = 7.5
#     sessionLocal.commit()

# student_obj = sessionLocal.query(Student).filter_by(id=4).first()
# if student_obj != None:
#     sessionLocal.delete(student_obj)
#     sessionLocal.commit()
