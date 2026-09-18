import sqlite3
import streamlit as st
from pathlib import Path

_DB_PATH= str(Path(__file__).parent.parent.parent/"data.db")

@st.cache_resource
def _get_connection():
    conn= sqlite3.connect(_DB_PATH,check_same_thread=False)
    conn.row_factory=sqlite3.Row
    return conn

def init_db():
    conn = _get_connection()

    with conn:
        conn.execute("""
                     create table if not exists users(
                     id integer primary key autoincrement,
                     username text unique not null,
                     created_at timestamp default current_timestamp
                     ) 
                     """)
        conn.execute("""
                     create table if not exists exercises(
                     id integer primary key autoincrement,
                     user_id integer not null references users(id),
                     exercise_name text not null,
                     reps integer not null default 0,
                     sets integer not null default 0,
                     time integer not null default 0,
                     created_at timestamp default current_timestamp
                     )""")


def get_user(username):
    conn = _get_connection()

    return conn.execute("""
                        select * from users 
                        where username = ?""", (username,)).fetchone()

def create_user(username):
    conn=_get_connection()

    with conn:
        conn.execute("""
                    insert into users(username)
                    values(?)""",(username,))

    return get_user(username)

def get_or_create_user(username):
    user=get_user(username)
    if user is None:
        user=create_user(username)

    return user

def add_exercise(user_id,exercise_name,reps,sets,time):
    conn= _get_connection()

    with conn:
        existing=conn.execute("""
                              select * from exercises 
                              where user_id=? and exercise_name=? and date("created_at")=date("now")""",(user_id,exercise_name)).fetchone()

        if existing:
            conn.execute("""
                        update exercises 
                        set reps=reps+?, sets=sets+?, time=time+? where id=?""",(reps,sets,time,existing["id"]))

        else:
            conn.execute("""
                        insert into exercises (user_id,exercise_name,reps,sets,time)
                        values(?,?,?,?,?)""", (user_id,exercise_name,reps,sets,time))


def get_user_exercises(user_id):
    conn=_get_connection()

    return conn.execute("""
                        select * from exercises 
                        where user_id = ?""",(user_id,)).fetchall()