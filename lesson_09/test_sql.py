from sqlalchemy import create_engine, text

bd_connection = 'postgresql://postgres:mypassword@localhost:5432/lesson_09'
engine = create_engine(bd_connection)


def test_insert():
    connection = engine.connect()
    transaction = connection.begin()
    sql = text(
        'INSERT INTO teacher(teacher_id, email, group_id) '
        'VALUES (:new_teacher_id, :new_email, :new_group_id)'
    )
    connection.execute(
        sql, {'new_teacher_id': 52356, 'new_email': 'simon.riley@gmail.com',
              'new_group_id': 57}
    )
    select_sql = text('SELECT * FROM teacher WHERE teacher_id = :id')
    result = connection.execute(select_sql, {'id': 52356})
    rows = result.fetchall()
    assert len(rows) == 1
    delete_sql = text('DELETE FROM teacher WHERE teacher_id = :id')
    connection.execute(delete_sql, {'id': 52356})
    transaction.commit()
    connection.close()


def test_update():
    connection = engine.connect()
    transaction = connection.begin()
    sql = text(
        'INSERT INTO teacher(teacher_id, email, group_id) '
        'VALUES (:new_teacher_id, :new_email, :new_group_id)'
    )
    connection.execute(
        sql, {'new_teacher_id': 52356, 'new_email': 'simon.riley@gmail.com',
              'new_group_id': 57}
    )
    sql = text('UPDATE teacher SET email = :new_email WHERE teacher_id = :id')
    connection.execute(sql, {'new_email': 'ghost.141@gmail.com', 'id': 52356})
    select_sql = text('SELECT email FROM teacher WHERE teacher_id = :id')
    result = connection.execute(select_sql, {'id': 52356})
    row = result.fetchone()
    assert row.email == 'ghost.141@gmail.com'
    delete_sql = text('DELETE FROM teacher WHERE teacher_id = :id')
    connection.execute(delete_sql, {'id': 52356})
    transaction.commit()
    connection.close()


def test_delete():
    connection = engine.connect()
    transaction = connection.begin()
    sql = text(
        'INSERT INTO teacher(teacher_id, email, group_id) '
        'VALUES (:new_teacher_id, :new_email, :new_group_id)'
    )
    connection.execute(
        sql, {'new_teacher_id': 52356, 'new_email': 'simon.riley@gmail.com',
              'new_group_id': 57}
    )
    delete_sql = text('DELETE FROM teacher WHERE teacher_id = :id')
    connection.execute(delete_sql, {'id': 52356})
    select_sql = text('SELECT * FROM teacher WHERE teacher_id = :id')
    result = connection.execute(select_sql, {'id': 52356})
    rows = result.fetchall()
    assert len(rows) == 0
    transaction.commit()
    connection.close()
