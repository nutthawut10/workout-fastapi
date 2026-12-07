"""Simple database connectivity test script for workout activities."""

from server import get_db_connection


def main():
    con = get_db_connection()
    try:
        with con.cursor() as cur:
            sql = "SELECT id FROM tb_workout_inputdata ORDER BY wo_date DESC"
            cur.execute(sql)
            datas = cur.fetchall()
            for row in datas:
                print(row["id"])
    finally:
        con.close()


if __name__ == "__main__":
    main()
