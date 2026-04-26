# IMDb Scraper API

Este projeto é uma API REST construída com Django e Django Rest Framework, que utiliza o Celery e o Selenium em segundo plano para realizar o web scraping periódico (a cada 2 horas) dos filmes mais populares do IMDb.

## Pré-requisitos

Para executar este projeto, você precisa ter instalados na sua máquina:
- [Docker](https://www.docker.com/get-started)
- [Docker Compose](https://docs.docker.com/compose/install/)

## Passos para subir os containers

O ambiente inteiro (banco de dados PostgreSQL, Redis, servidor web Django e workers do Celery) foi containerizado para facilitar a execução.

1. **Abra o seu terminal** e navegue até o diretório raiz do projeto (onde está o arquivo `docker-compose.yml`).
2. **Execute o comando de build e inicialização:**

   ```bash
   docker-compose up --build
   ```

   > **Nota:** A flag `--build` garante que as dependências do sistema operacional (como o Chromium e o driver do Selenium) e as bibliotecas do Python sejam devidamente instaladas na criação da imagem.

3. **Aguarde a inicialização.** O sistema configurará automaticamente o banco de dados (realizando as *migrations*) e iniciará o servidor na porta `8000`. Além disso, o worker do Celery executará a **primeira captura de dados do IMDb imediatamente após a inicialização**. Depois disso, ele executará a tarefa a cada 2 horas.

## Exemplos de uso da API

Após os containers subirem e o *scraper* terminar a execução inicial (pode demorar alguns segundos), a API estará disponível no endereço `http://localhost:8000`.

### Listar Filmes Populares

**URL:** `/api/filmes/`  
**Método HTTP:** `GET`

Este endpoint retorna a lista dos filmes raspados, ordenados pela popularidade.

**Exemplo de requisição via terminal (cURL):**

```bash
curl -X GET http://localhost:8000/api/filmes/
```

**Exemplo de Resposta:**

```json
[
    {
        "Title": "Husband, Father, Killer: The Alyssa Pladl Story",
        "Ranking": 1,
        "Year": "2024",
        "Duration": 87,
        "Age Rating": "TV-14",
        "IMDb Rating": 6.8,
        "Vote Count": 12500
    },
    {
        "Title": "Busboys",
        "Ranking": 2,
        "Year": "2024",
        "Duration": 97,
        "Age Rating": "R",
        "IMDb Rating": 7.1,
        "Vote Count": 3400
    },
    {
        "Title": "Brothers Under Fire",
        "Ranking": 3,
        "Year": "2025",
        "Duration": 101,
        "Age Rating": "PG-13",
        "IMDb Rating": 7.5,
        "Vote Count": 8900
    }
]
```

### Como acionar a raspagem de dados manualmente (Opcional)

Caso você deseje rodar a tarefa de captura do IMDb manualmente fora do cronograma de 2 horas, execute o comando abaixo em um novo terminal:

```bash
docker-compose exec web python manage.py shell -c "from movies.tasks import scrape_imdb_popular; scrape_imdb_popular()"
```
