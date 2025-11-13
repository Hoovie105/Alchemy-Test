from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError

# Database setup
DATABASE_URL = "SUPERSECRET"
engine = create_engine(DATABASE_URL, echo=True)
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

# User model
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)

    def __repr__(self):
        return f"<User(name={self.name}, email={self.email})>"

# Create table
Base.metadata.create_all(engine)

# Add users
def add_user(name, email):
    existing_user = session.query(User).filter_by(email=email).first()
    if existing_user:
        return existing_user
    user = User(name=name, email=email)
    session.add(user)
    try:
        session.commit()
        return user
    except IntegrityError as e:
        session.rollback()
        return None

# List of users to add
users_to_add = [
    {"name": "Alice", "email": "alice@gmail.com"},
    {"name": "Bob", "email": "bob@gmail.com"},
    {"name": "Saif", "email": "saif@gmail.com"}
]

# Add users
for u in users_to_add:
    add_user(u["name"], u["email"])

# Query all users
all_users = session.query(User).all()
for user in all_users:
    print(user)

# Update a user
alice = session.query(User).filter_by(name="Alice").first()
if alice:
    alice.email = "alice123@gmail.com"
    session.commit()
    
# Delete a user
user_to_delete = session.query(User).filter_by(name="Bob").first()
if user_to_delete:
    session.delete(user_to_delete)
    session.commit()

'''
SAMPLE OUTPUT:
test=# SELECT * FROM users;
 id | name  |       email
----+-------+--------------------
  3 | Saif  | saif@gmail.com
  1 | Alice | alice123@gmail.com
(2 rows)

'''