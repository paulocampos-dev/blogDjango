import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'djangoblog.settings')
django.setup()

from blog.models import Category, Post, Comment
from django.contrib.auth import get_user_model

User = get_user_model()

# Create categories
print("Creating categories...")
astronomia = Category.objects.create(
    nome="Astronomia",
    descricao="Estudos sobre o universo e corpos celestes"
)

biologia = Category.objects.create(
    nome="Biologia",
    descricao="Ciência da vida e organismos vivos"
)

fisica = Category.objects.create(
    nome="Física",
    descricao="Leis fundamentais da natureza"
)

print("Categories created: Astronomia, Biologia, Física")

# Get users
admin = User.objects.get(username='admin')
joao = User.objects.get(username='joao')
maria = User.objects.get(username='maria')
pedro = User.objects.get(username='pedro')

# Create Post 1: No comments, 1 category
print("\nCreating Post 1...")
post1 = Post.objects.create(
    titulo="Descoberta de Exoplaneta na Zona Habitável",
    conteudo="""
        <h3>Um Novo Mundo Potencialmente Habitável</h3>
        <p>Astrônomos anunciaram a descoberta de um <strong>exoplaneta</strong> localizado na zona habitável de sua estrela,
        a aproximadamente 100 anos-luz da Terra.</p>
        <p>O planeta, chamado <em>Kepler-442b</em>, tem características que sugerem a possibilidade de água líquida em sua superfície,
        um ingrediente essencial para a vida como a conhecemos.</p>
        <p>Esta descoberta representa um marco importante na busca por vida extraterrestre e nos ajuda a entender melhor
        a diversidade de sistemas planetários no universo.</p>
    """
)
post1.categorias.add(astronomia)
print("Post 1 created")

# Create Post 2: With comments, 2+ categories
print("\nCreating Post 2...")
post2 = Post.objects.create(
    titulo="A Teoria da Relatividade Explicada",
    conteudo="""
        <h3>Einstein e a Revolução na Física</h3>
        <p>A <strong>Teoria da Relatividade</strong> de Albert Einstein mudou fundamentalmente nossa compreensão do espaço,
        tempo e gravidade.</p>
        <p>A teoria tem duas partes principais:</p>
        <ul>
            <li><strong>Relatividade Especial (1905):</strong> Tempo e espaço são relativos ao observador</li>
            <li><strong>Relatividade Geral (1915):</strong> A gravidade é uma curvatura do espaço-tempo</li>
        </ul>
        <p>Uma das consequências mais famosas é a equação <em>E=mc²</em>, que mostra a equivalência entre massa e energia.</p>
        <p>Esta teoria foi confirmada por inúmeras observações, incluindo a detecção de <strong>ondas gravitacionais</strong> em 2015.</p>
    """
)
post2.categorias.add(fisica, astronomia)
print("Post 2 created")

# Add comments to Post 2
Comment.objects.create(
    post=post2,
    autor=joao,
    texto="Excelente explicação! A relatividade realmente mudou nossa visão do universo."
)
Comment.objects.create(
    post=post2,
    autor=maria,
    texto="Sempre achei fascinante como Einstein conseguiu prever as ondas gravitacionais décadas antes de serem detectadas."
)
Comment.objects.create(
    post=post2,
    autor=pedro,
    texto="A equação E=mc² é provavelmente a mais famosa da física. Incrível como massa e energia são intercambiáveis!"
)
print("Comments added to Post 2")

# Create Post 3: With comments, 2+ categories
print("\nCreating Post 3...")
post3 = Post.objects.create(
    titulo="CRISPR: A Revolução na Edição Genética",
    conteudo="""
        <h3>A Ferramenta que Está Transformando a Biologia</h3>
        <p><strong>CRISPR-Cas9</strong> é uma tecnologia revolucionária que permite editar genes com precisão sem precedentes.</p>
        <p>Descoberta originalmente em bactérias como um sistema de defesa imunológico, CRISPR foi adaptada para:</p>
        <ul>
            <li>Corrigir mutações genéticas causadoras de doenças</li>
            <li>Desenvolver novos tratamentos para câncer</li>
            <li>Criar culturas agrícolas mais resistentes</li>
            <li>Estudar a função de genes específicos</li>
        </ul>
        <p>Em 2020, as cientistas <em>Jennifer Doudna</em> e <em>Emmanuelle Charpentier</em> receberam o Prêmio Nobel de Química
        por desenvolver esta tecnologia.</p>
        <p>Apesar do enorme potencial, CRISPR também levanta importantes questões <strong>éticas</strong> sobre os limites
        da manipulação genética.</p>
    """
)
post3.categorias.add(biologia, fisica)
print("Post 3 created")

# Add comments to Post 3
Comment.objects.create(
    post=post3,
    autor=maria,
    texto="CRISPR tem um potencial incrível para curar doenças genéticas. A medicina do futuro está aqui!"
)
Comment.objects.create(
    post=post3,
    autor=joao,
    texto="As implicações éticas são realmente importantes. Precisamos de um debate amplo sobre até onde podemos ir."
)
print("Comments added to Post 3")

print("\n" + "="*50)
print("Database populated successfully!")
print("="*50)
print(f"Categories: {Category.objects.count()}")
print(f"Posts: {Post.objects.count()}")
print(f"Comments: {Comment.objects.count()}")
print(f"Users: {User.objects.count()}")
