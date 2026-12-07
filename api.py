"""FastAPI REST endpoints for querying workout activities and members from MySQL."""

import os
from dotenv import load_dotenv
from fastapi import FastAPI
import uvicorn

from server import get_db_connection

load_dotenv()

app = FastAPI(title="Workout FastAPI - Activity & Member API", version="1.0.0")


@app.get("/all_activity")
def all_activity():
    """Return all workout activity records ordered by newest timestamp."""
    con = get_db_connection()
    try:
        with con.cursor() as cur:
            sql = "SELECT * FROM tb_workout_inputdata ORDER BY wo_datetimestamp DESC"
            cur.execute(sql)
            datas = cur.fetchall()
    finally:
        con.close()

    return [
        {
            "id": row["id"],
            "mem_user": row["mem_user"],
            "wo_fname": row["wo_fname"],
            "wo_pic": row["wo_pic"],
            "wo_time": row["wo_time"],
            "wo_distance": row["wo_distance"],
            "wo_date": row["wo_date"],
            "wo_checking": row["wo_checking"],
            "wo_comment": row["wo_comment"],
            "wo_approvedby": row["wo_approvedby"],
            "wo_linenoti_check": row["wo_linenoti_check"],
            "wo_datetimestamp": row["wo_datetimestamp"],
        }
        for row in datas
    ]


@app.get("/member")
def member():
    """Return all registered members."""
    con = get_db_connection()
    try:
        with con.cursor() as cur:
            sql = "SELECT * FROM tb_member"
            cur.execute(sql)
            datas = cur.fetchall()
    finally:
        con.close()

    return [
        {
            "mem_id": row["mem_id"],
            "mem_fname": row["mem_fname"],
            "mem_lname": row["mem_lname"],
            "mem_sex": row["mem_sex"],
            "mem_age": row["mem_age"],
            "mem_company": row["mem_company"],
            "mem_birdthdate": row["mem_birdthdate"],
            "mem_email": row["mem_email"],
            "mem_user": row["mem_user"],
            "mem_class": row["mem_class"],
            "mem_class1": row["mem_class1"],
        }
        for row in datas
    ]


if __name__ == "__main__":
    api_host = os.getenv("API_HOST", "0.0.0.0")
    api_port = int(os.getenv("API_PORT", "8000"))
    uvicorn.run(app, host=api_host, port=api_port)
