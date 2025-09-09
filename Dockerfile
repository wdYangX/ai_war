FROM python:3.11-slim

WORKDIR /app

# set environment variables
#### prevents Python from copying pyc files to the container.
ENV PYTHONDONTWRITEBYTECODE 1
#### python output is set straighto the terminal with out buffering it first
ENV PYTHONUNBUFFERED 1

# install dependencies
RUN pip install --upgrade pip

COPY . .

RUN apt-get update && apt-get install -y libglib2.0-0 libgl1-mesa-glx && rm -rf /var/lib/apt/lists/*

RUN apt-get update && apt-get install -y libgl1-mesa-dev

# install poetry
RUN pip install poetry

# install dependencies
RUN poetry config virtualenvs.create false
RUN poetry install


ENTRYPOINT ["sh", "start.sh"]