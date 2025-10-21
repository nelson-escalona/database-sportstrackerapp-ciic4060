# SportsTracker Project

---

## Project Overview

This repository contains the backend for **SportsTracker**, a sports/exercise management application.

Phase 1 focuses on:

- **Database Setup**: PostgreSQL database hosted on Heroku.

- **ETL Pipeline**: Data extraction, transformation, and loading scripts.

Phase 2 focuses on:

- **Hosted REST API**: REST API implementation to interact with the database.

- **Postman Collection**: Endpoints for every route for testing.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Setup](#setup-instructions)
- [API Link](#api-link)
- [How to use the API](#how-to-use-the-api)
- [Postman Collection](#postman-collection)
- [Credentials Folder](#credentials-folder)
- [Chatbot Setup](#chatbot-setup)
- [fileHandler.py](#filehandlerpy)

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/ManuelRodriguezRUM/databaseintro-sportstracker-spring2025-lasbestiasencalculo.git
cd databaseintro-sportstracker-spring2025-lasbestiasencalculo
```

### 2. Set up Virtual Environment

Create and activate the virtual environment:

```bash
python3 -m venv venv  # earlier version for compatible dependencies
source venv/bin/activate  # Linux/Mac
.\venv\Scripts\activate   # Windows
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Run PostgreSQL Database with Docker

Start the PostgreSQL container:

```bash
docker-compose up -d
```

This will:

- Create a container named `sports-db`
- Map port 5431 on your host to 5432 in the container
- Create database "sportstracker-db"
- Automatically load the schema from `sql/schema.sql`

Now, to connect with SQLTools

1. Install Extensions

    - SQLTools

    - SQLTools PostgreSQL Driver

2. Configuring the Connection

    ```json
      {
      "name": "SportsTracker DB",
      "driver": "PostgreSQL",
      "host": "localhost",
      "port": 5431,
      "database": "sportstracker-db",
      "username": "admin",
      "password": "admin"
      }
    ```

### 4. Verify Schema & Test Queries

Run

```bash
  python3 ETL/__main__.py
```

This executes a python script that includes all etl scripts in one place.

You should see the data inside the local container using the SQLTools shown above.

#### 5. Stop and Remove the Container

When you're done working with the database:

```bash
# Stop the container while preserving data
docker-compose down

# To completely remove the container and data volumes
docker-compose down -v
```

### 6. View Container Status

Checks if containers are running:

```bash
docker ps -a
```

---

## API Link

[Las Bestias en Calculo API](https://db-term-project-838448ac7a11.herokuapp.com)

---

### How to use the API

To use a specific route you'd have to add ***/{name_of_the_route}*** to the end of the link.

For example, if you wanted to get all athletes, you would do:

``` bash
https://db-term-project-838448ac7a11.herokuapp.com/athlete
```

***/athlete*** being the route added to get all athletes

---

## Postman Collection

A Postman collection is available inside the ***Collection*** directory. \
The file is called: ***Heroku_API.postman_collection.json***

---

## Credentials Folder

The credentials folder is located at `REST_API/credentials/` in the project structure. This folder contains configuration files necessary for database connectivity.

### Required Files

- `local_cred.ini` - For connecting to local development database
- `cloud_cred.ini` - For connecting to the cloud/production database

---

## Chatbot Setup

### 1. Installing it

Ollama is the local LLM server that powers the chatbot's responses

Go to [Ollama's website](https://ollama.com/) and download Ollama locally

```bash

# This starts the Ollama server
ollama serve

# In a new terminal, we pull the llama3.2 model
ollama pull llama3.2:latest

# Verify the model is available
ollama list
```

### 2. Testing the Chatbot

```bash
# From root directory
python src/test.py
```

---

## fileHandler.py

*fileHandler.py* processes the *exercise_documents.jsonl* file and
adds the information to the database in the most optimal way for AI searching.

The production database is loaded with the data from *exercise_documents.jsonl* (inside the `exercise_embeddings` table).

Also, the DAO has a function to get the closest embeddings given an embedding (STILL TO TEST).

To set up the local database for testing, follow these instructions:

### 1. Open up a terminal (Any terminal, can be one in Docker)

### 2. Type the following command

```bash
docker exec container-name bash
```

`container-name` being the name of the container. (the name of the container can be found running `docker ps`)

### 3. After this, you should be inside the terminal of the docker container. Run the follwoing commands

```bash
apt-get update

apt-get install -y postgresql-server-dev-all gcc make

apt-get install -y git
```

This will ensure the container is ready to install *pgvector*.

### 4. Run the following commands to install and compile *pgvector* in the container

```bash
git clone https://github.com/pgvector/pgvector.git

cd pgvector

make

make install
```

### 5. Once this is finished, pgvector is successfully installed and you can run `exit` to exit the containers terminal

### 6. Finally, go to Datagrip and run the following commands to set up the database itself and to create the table

`CREATE EXTENSION vector;`

`CREATE TABLE exercise_embeddings (id SERIAL PRIMARY KEY, exercise_id TEXT, text_chunk TEXT, embedding VECTOR(768));`

Now you're set up for local testing. Just run the *fileHandler.py* to load the *exercise_documents.jsonl* to the `exercise_embeddings` table.

(**NOTE**: Make sure to pass `True` to the DAO constructor since this would be on the local database.)
