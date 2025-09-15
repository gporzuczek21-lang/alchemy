from sqlalchemy import Table, Column, Integer, String, Text, Float, SmallInteger, Date, MetaData
from sqlalchemy import create_engine

engine = create_engine('sqlite:///database.db')

meta = MetaData()

clean_stations = Table(
   'clean_stations', meta,
   Column('id', Integer, primary_key=True),
   Column('station', String),
   Column('latitude', Float),
   Column('longitude', Float),
   Column('elevation', SmallInteger),
   Column('name', Text),
   Column('contry', String),
   Column('state', String),
)
clean_measure = Table(
    'clean_measure', meta,
   Column('id', Integer, primary_key=True),
   Column('date', Date),
   Column('precip', Float),
   Column('tobs', SmallInteger),
)

meta.create_all(engine)
print(engine.table_names())

