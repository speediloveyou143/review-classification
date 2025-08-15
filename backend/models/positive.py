from mongoengine import Document,StringField


class positive(Document):
    review=StringField()
    meta={
        "collection":"positive",
        "db_alias":"default"
    }