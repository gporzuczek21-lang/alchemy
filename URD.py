from new02 import engine, clean_measures, clean_station
from sqlalchemy import delete, update, select

conn = engine.connect()

dele = clean_station.delete()
print(dele)

dele_15 = delete(clean_measures).where(clean_measures.c.id == 15)
result = conn.execute(dele_15)

upd = clean_measures.update()
print(str(upd))

upd = (update(clean_measures).where(clean_measures.c.id == 16).values(tobs=1))
result1 = conn.execute(upd)

s = clean_measures.select()
print(str(s))
s = clean_measures.select().where(clean_measures.c.id > 7)
result2 = conn.execute(s)
for row in result2:
   print(row)

ser = clean_measures.select()
print(str(ser))
ser = clean_measures.select()
result3 = conn.execute(ser)
for ro in result3:
   print(ro)   