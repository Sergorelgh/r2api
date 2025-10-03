from flask import Flask, request
from flask_restful import Api, Resource
from sqlalchemy import text
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
api = Api(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mssql+pyodbc://sa:TempPa55wd#@mssql/FNLAccount?driver=ODBC+Driver+17+for+SQL+Server'
db = SQLAlchemy(app)

def create_eng():
    """
    Создает и возвращает объект engine для подключения к базе данных.
    Returns:
    engine: Объект engine для подключения к базе данных.
    """
    engine = db.engine

    return engine

class User(Resource):
    """
    Класс User наследуется от класса Resource и содержит методы для работы с пользователями.
    Методы:
    -------
    get_login_password(self):
        Получает логин и пароль пользователя из запроса.
    get(self):
        Получает логин и пароль пользователя, подключается к базе данных и выполняет SQL-запрос для выборки пользователя с указанным логином и паролем.
        Если пользователь найден, возвращает его идентификатор и код состояния 200.
        Если пользователь не найден, возвращает 0 и код состояния 400.
    post(self):
        Получает логин и пароль пользователя, подключается к базе данных и выполняет SQL-запрос для добавления нового пользователя с указанным логином и паролем.
        После выполнения запроса фиксирует изменения в базе данных.
    """

    def get_login_password(self):
        """
        Получает логин и пароль пользователя из запроса.
        Returns:
            login (str): Логин пользователя.
            password (str): Пароль пользователя.
        """
        login = request.args.get('login')
        password = request.args.get('password')
        return login, password

    def get(self):
        """
        Получает логин и пароль пользователя, подключается к базе данных и выполняет SQL-запрос 
        для выборки пользователя с указанным логином и паролем.
        Если пользователь найден, возвращает его идентификатор и код состояния 200.
        Если пользователь не найден, возвращает 0 и код состояния 400.
        Returns:
            user.fetchone()[0].strip(), 200: Идентификатор пользователя и код состояния 200, если пользователь найден.
            0, 400: 0 и код состояния 400, если пользователь не найден.
        """
        login, password = self.get_login_password()

        with create_eng().connect() as conn:
            user = conn.execute(text(f"SELECT [mUserId] FROM [FNLAccount].[dbo].[TblUser] WHERE [mUserId]='{login}' AND [mUserPswd]='{password}'"))
            if user.rowcount != 0:
                    return user.fetchone()[0].strip(), 200
            else:
                    return 0, 400

    def post(self):
        """
        Получает логин и пароль пользователя, подключается к базе данных и выполняет SQL-запрос для добавления нового пользователя с указанным логином и паролем.
        После выполнения запроса фиксирует изменения в базе данных.
        """
        login, password = self.get_login_password()

        with create_eng().connect() as conn:
            if conn.execute(text(f"INSERT INTO [FNLAccount].[dbo].[TblUser] (mUserId, mUserPswd, mChnSID, mNewId) values ('{login}', '{password}', 0, 1)")):
                conn.commit()
                return 1, 200
            else:
                return 0, 500


api.add_resource(User, '/user')


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
