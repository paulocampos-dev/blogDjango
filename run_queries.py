import os
import django
import sqlite3

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoblog.settings')
django.setup()

from django.conf import settings

# Connect to the database
db_path = settings.DATABASES['default']['NAME']
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

print("="*70)
print("QUERY 1: All posts ordered by date (newest first)")
print("="*70)
cursor.execute("SELECT * FROM blog_post ORDER BY data_postagem DESC;")
rows = cursor.fetchall()
for row in rows:
    print(row)

print("\n" + "="*70)
print("QUERY 2: All comments for Post ID 2")
print("="*70)
cursor.execute("SELECT * FROM blog_comment WHERE post_id = 2;")
rows = cursor.fetchall()
for row in rows:
    print(row)

print("\n" + "="*70)
print("QUERY 3: Comments with post info (without post_id column)")
print("="*70)
cursor.execute("""
SELECT
    c.id,
    c.autor_id,
    c.texto,
    c.data_postagem,
    p.titulo,
    p.data_postagem as post_date
FROM blog_comment c
JOIN blog_post p ON c.post_id = p.id
WHERE c.post_id = 2;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print("\n" + "="*70)
print("QUERY 4: Posts in Category ID 1 (Astronomia)")
print("="*70)
cursor.execute("""
SELECT c.*, p.*
FROM blog_category c
JOIN blog_post_categorias pc ON c.id = pc.category_id
JOIN blog_post p ON pc.post_id = p.id
WHERE c.id = 1;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print("\n" + "="*70)
print("QUERY 5: Categories with 2 or more posts")
print("="*70)
cursor.execute("""
SELECT c.id, c.nome, COUNT(pc.post_id) as total_posts
FROM blog_category c
JOIN blog_post_categorias pc ON c.id = pc.category_id
GROUP BY c.id, c.nome
HAVING COUNT(pc.post_id) >= 2;
""")
rows = cursor.fetchall()
for row in rows:
    print(row)

print("\n" + "="*70)
print("All queries executed successfully!")
print("="*70)

conn.close()
