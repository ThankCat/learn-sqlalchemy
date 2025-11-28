from learn_sqlalchemy.init_table.init_table import engine, person_table

person_insert = person_table.insert()
tom_insert = person_insert.values(
    [
        {"name": "Amy", "birthday": "2000-10-10"},
        {"name": "Hover", "birthday": "1995-05-05"},
    ]
)

with engine.connect() as conn:
    conn.execute(tom_insert)
    conn.commit()
