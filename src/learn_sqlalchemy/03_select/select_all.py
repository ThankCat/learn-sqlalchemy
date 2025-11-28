from sqlalchemy.sql import and_, or_

from learn_sqlalchemy.init_table.init_table import engine, person_table

with engine.connect() as conn:
    query = person_table.select().where(
        or_(
            person_table.c.name == "Hover",
            and_(person_table.c.birthday > "2000-01-01", person_table.c.name == "Amy"),
        )
    )
    result_set = conn.execute(query)

    # print(result_set.first())
    # print(result_set.all())
    print(result_set.fetchall())
