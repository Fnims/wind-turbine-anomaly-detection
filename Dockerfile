#steps and instructions to run the server

FROM python:3.11

WORKDIR /app

#copy the rest of our project into the container
COPY . .

RUN pip install pandas numpy

CMD ["python", "Aerogridfile.py"]

