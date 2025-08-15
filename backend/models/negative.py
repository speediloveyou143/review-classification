from mongoengine import Document,StringField


class negative(Document):
    review=StringField()
    meta={
        "collection":"negative",
        "db_alias":"default"
    }