import pymysql
from datetime import datetime


def maak_verbinding():
    return pymysql.connect(
        host="127.0.0.1", user="ashraf", password="1234ABC", database="hogerlager"
    )

def sla_resultaat_op(spelernaam, score):
    connectie = maak_verbinding()
    with connectie:
        with connectie.cursor() as cursor:
            query = (
                "INSERT INTO resultaten (spelernaam, score, gespeeld_op) "
                "VALUES (%s, %s, %s)"
            )
            cursor.execute(query, (spelernaam, score, datetime.now()))
        connectie.commit()

def haal_top_5_op():
    connectie = maak_verbinding()
    with connectie:
        with connectie.cursor() as cursor:
            query = (
                "SELECT spelernaam, score FROM resultaten "
                "ORDER BY score DESC LIMIT 5"
            )
            cursor.execute(query)
            return cursor.fetchall()