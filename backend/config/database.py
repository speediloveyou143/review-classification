from mongoengine import connect


def db_connect():
    connect(db='movieReviews',host='mongodb://localhost:27017/',alias='default')
    print("data base connected✅")