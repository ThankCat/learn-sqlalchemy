import sqlalchemy

engine = sqlalchemy.create_engine(
    "mysql+pymysql://root:951215chenhao@localhost:3306/learn_sqlalchemy", echo=True
)

mate_data = sqlalchemy.MetaData()

person_table = sqlalchemy.Table(
    "person",
    mate_data,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True, autoincrement=True),
    sqlalchemy.Column("name", sqlalchemy.String(50), nullable=False, unique=True),
    sqlalchemy.Column("birthday", sqlalchemy.Date, nullable=False),
)

mate_data.create_all(engine)
