FROM python:3.11
RUN apt-get update
RUN apt-get install -y unixodbc
RUN apt-get install -y unixodbc-dev
RUN apt-get install -y curl
RUN apt-get install -y gnupg
RUN curl https://packages.microsoft.com/keys/microsoft.asc | apt-key add -
RUN curl https://packages.microsoft.com/config/debian/10/prod.list > /etc/apt/sources.list.d/mssql-release.list
RUN apt-get update
RUN ACCEPT_EULA=Y apt-get install -y msodbcsql17
WORKDIR /flask/
COPY app_api.py /flask/
RUN pip install flask
RUN pip install flask-restful
RUN pip install flask-sqlalchemy
RUN pip install sqlalchemy
RUN pip install pyodbc
ENTRYPOINT [ "python" ]
CMD ["app_api.py"]