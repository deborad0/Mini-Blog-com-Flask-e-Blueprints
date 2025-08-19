import csv
import os

CSV_FILE = 'posts.csv'  # Nome do arquivo CSV

# Função para garantir que o arquivo existe
def init_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['title', 'content'])  # Cabeçalho

# Função para ler todos os posts
def load_posts():
    init_csv()
    posts = []
    with open(CSV_FILE, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            posts.append({'title': row['title'], 'content': row['content']})
    return posts

# Função para salvar todos os posts
def save_posts(posts):
    with open(CSV_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['title', 'content'])
        writer.writeheader()
        writer.writerows(posts)

# Função para adicionar um post sem sobrescrever
def append_post(post):
    init_csv()
    with open(CSV_FILE, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['title', 'content'])
        writer.writerow(post)
