# 📝 DjangoBlog - Blog de Ciência com Django

Blog completo desenvolvido em Django 4.2 com sistema de posts, comentários e categorias. Tema: Ciência (Astronomia, Biologia, Física).

---

## 🚀 Como Rodar o Projeto

### Pré-requisitos
- Python 3.10+ (projeto desenvolvido com Python 3.14.0)
- Git

### Passo 1: Clone o Repositório (se aplicável)
```bash
git clone <url-do-repositorio>
cd blogDjango
```

### Passo 2: Crie e Ative o Ambiente Virtual

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python -m venv venv
source venv/bin/activate
```

### Passo 3: Instale as Dependências
```bash
pip install -r requirements.txt
```

### Passo 4: Execute as Migrações (se necessário)
```bash
python manage.py migrate
```

### Passo 5: Inicie o Servidor
```bash
python manage.py runserver
```

### Passo 6: Acesse a Aplicação

- **Site Principal**: http://127.0.0.1:8000/
- **Admin**: http://127.0.0.1:8000/admin/

---

## 🔐 Credenciais de Acesso

### Superusuário (Admin)
- **Username**: `admin`
- **Email**: admin@example.com
- **Password**: `admin123`

### Usuários de Teste (para comentários)
- **joao** / `pass123`
- **maria** / `pass123`
- **pedro** / `pass123`

---

## 📂 Estrutura do Projeto

```
djangoblog/
├── djangoblog/              # Configurações do projeto
│   ├── settings.py          # Configurações Django
│   ├── urls.py              # URLs principais
│   └── wsgi.py
├── blog/                    # App principal
│   ├── migrations/          # Migrações do banco de dados
│   ├── models.py            # Modelos: Post, Comment, Category
│   ├── views.py             # Views (CBVs)
│   ├── forms.py             # PostForm
│   ├── urls.py              # URLs do blog
│   └── admin.py             # Configuração do admin
├── templates/               # Templates HTML
│   ├── base.html           # Template base
│   └── blog/               # Templates do blog
│       ├── post_list.html
│       ├── post_detail.html
│       ├── post_form.html
│       ├── post_confirm_delete.html
│       ├── comment_form.html
│       ├── category_list.html
│       └── category_detail.html
├── venv/                    # Ambiente virtual (não versionado)
├── db.sqlite3              # Banco de dados SQLite (não versionado)
├── manage.py               # CLI do Django
├── requirements.txt        # Dependências
├── .gitignore             # Arquivos ignorados pelo Git
├── populate_db.py         # Script para popular o banco
├── run_queries.py         # Script para executar queries SQL
└── README.md              # Este arquivo
```

---

## ✅ VERIFICAÇÃO DE TAREFAS - ESPECIFICAÇÃO COMPLETA

### 🔧 CONFIGURAÇÃO INICIAL

#### Tecnologias e Versões
- ✅ **Python**: 3.14.0 (requisito: 3.10+)
- ✅ **Django**: 4.2 instalado via `pip install django==4.2`
- ✅ **Banco de dados**: SQLite (padrão)
- ✅ **Frontend**: Bootstrap 5 via CDN
- ✅ **Tema**: Posts sobre Ciência

#### Estrutura do Projeto
- ✅ Projeto `djangoblog/` criado
- ✅ App `blog/` criado
- ✅ Templates organizados em `templates/blog/`
- ✅ `.gitignore` configurado (db.sqlite3, __pycache__, *.pyc, .env, venv/)
- ✅ `requirements.txt` criado com `django==4.2`

---

### 📦 PARTE 1: CRUD de Posts (3 versões com commits)

#### ✅ Modelo Post
```python
class Post(models.Model):
    titulo = models.CharField(max_length=200)
    conteudo = models.TextField(help_text="Aceita código HTML")
    data_postagem = models.DateTimeField(auto_now_add=True)
    categorias = models.ManyToManyField(Category, related_name='posts', blank=True)

    class Meta:
        ordering = ['-data_postagem']
```

#### ✅ Admin Registrado
- ✅ `@admin.register(Post)` com `list_display` e `search_fields`

#### ✅ URLs do App
- ✅ Namespace `app_name = 'blog'`
- ✅ Todas as URLs nomeadas:
  - `post_list`, `post_detail`, `post_create`, `post_update`, `post_delete`

#### ✅ Template Base
- ✅ Bootstrap 5 CDN incluído
- ✅ Navbar dark com links para Posts, Novo Post, Categorias
- ✅ Container com `{% block content %}`

#### ✅ VERSÃO 1: Views Funcionais SEM Django Forms
**Commit**: `feat: views funcionais sem Django forms` ✅
- ✅ Views usando `request.POST` sem validação
- ✅ Funções: `post_list`, `post_detail`, `post_create`, `post_update`, `post_delete`
- ✅ Templates criados: post_list, post_detail, post_form, post_confirm_delete
- ✅ Filtro `|safe` para conteúdo HTML
- ✅ Filtro `|date:"d/m/Y H:i"` para datas

#### ✅ VERSÃO 2: Views Funcionais COM Django Forms
**Commit**: `feat: views funcionais com Django forms` ✅
- ✅ `blog/forms.py` criado com `PostForm` (ModelForm)
- ✅ Widgets com classes Bootstrap (`form-control`)
- ✅ Views atualizadas com `form.is_valid()`
- ✅ Template usando `{{ form.as_p }}`

#### ✅ VERSÃO 3: Views com Classes Genéricas (CBV)
**Commit**: `feat: views com classes genéricas (CBV)` ✅
- ✅ Todas as views convertidas para CBVs
- ✅ Classes: `PostListView`, `PostDetailView`, `PostCreateView`, `PostUpdateView`, `PostDeleteView`
- ✅ `reverse_lazy` usado para success_url
- ✅ URLs usando `.as_view()`

---

### 💬 PARTE 2: Sistema de Comentários

**Branch**: `comments` ✅ (criado e merged para main)
**Commit**: `feat: sistema de comentários` ✅

#### ✅ Modelo Comment
```python
class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    texto = models.TextField()
    data_postagem = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-data_postagem']  # Mais recente primeiro
```

#### ✅ Admin Registrado
- ✅ `@admin.register(Comment)` com `list_display` e `list_filter`

#### ✅ View de Comentário
- ✅ `@login_required` implementado
- ✅ Função `comment_create` criada
- ✅ Redireciona para `post_detail` após criação

#### ✅ Templates
- ✅ `post_detail.html` atualizado com:
  - Contador de comentários `{{ post.comments.count }}`
  - Botão "Adicionar Comentário"
  - Loop exibindo todos os comentários
  - Autor e data formatada
- ✅ `comment_form.html` criado

#### ✅ Usuários Criados
- ✅ Superusuário: `admin` / `admin123`
- ✅ Usuários de teste: `joao`, `maria`, `pedro` (todos com senha `pass123`)

---

### 🏷️ PARTE 3: Sistema de Categorias

**Branch**: `categories` ✅ (criado e merged para main)
**Commit**: `feat: sistema de categorias` ✅

#### ✅ Modelo Category
```python
class Category(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = 'Categories'
```

#### ✅ Relação ManyToMany
- ✅ Campo `categorias` adicionado ao modelo Post
- ✅ `related_name='posts'` configurado
- ✅ `blank=True` permitido

#### ✅ Admin Registrado
- ✅ `@admin.register(Category)` implementado

#### ✅ Views de Categoria
- ✅ `CategoryListView` (ListView)
- ✅ `CategoryDetailView` (DetailView)

#### ✅ URLs
- ✅ `categorias/` → category_list
- ✅ `categoria/<int:pk>/` → category_detail

#### ✅ Templates
- ✅ `base.html` atualizado com link "Categorias"
- ✅ `post_detail.html` exibe categorias como badges com links
- ✅ `category_list.html` criado (lista todas as categorias)
- ✅ `category_detail.html` criado (exibe posts da categoria)

---

### 📊 PARTE 4: Popular Banco de Dados

#### ✅ 3 Categorias Criadas
1. ✅ **Astronomia** - "Estudos sobre o universo e corpos celestes"
2. ✅ **Biologia** - "Ciência da vida e organismos vivos"
3. ✅ **Física** - "Leis fundamentais da natureza"

#### ✅ 3 Posts sobre Ciência

**Post 1: SEM comentários, 1 categoria** ✅
- **Título**: "Descoberta de Exoplaneta na Zona Habitável"
- **Conteúdo**: HTML sobre descoberta de exoplaneta (com `<h3>`, `<p>`, `<strong>`, `<em>`)
- **Categorias**: Astronomia
- **Comentários**: 0

**Post 2: COM comentários, 2+ categorias** ✅
- **Título**: "A Teoria da Relatividade Explicada"
- **Conteúdo**: HTML sobre relatividade (com listas `<ul>`, formatação)
- **Categorias**: Física, Astronomia
- **Comentários**: 3
  - joao: "Excelente explicação! A relatividade realmente mudou nossa visão do universo."
  - maria: "Sempre achei fascinante como Einstein conseguiu prever as ondas gravitacionais..."
  - pedro: "A equação E=mc² é provavelmente a mais famosa da física..."

**Post 3: COM comentários, 2+ categorias** ✅
- **Título**: "CRISPR: A Revolução na Edição Genética"
- **Conteúdo**: HTML sobre CRISPR (com listas, formatação)
- **Categorias**: Biologia, Física
- **Comentários**: 2
  - maria: "CRISPR tem um potencial incrível para curar doenças genéticas..."
  - joao: "As implicações éticas são realmente importantes..."

#### ✅ Totais
- **Posts**: 3 ✓
- **Categorias**: 3 ✓
- **Comentários**: 5 (4-6 conforme especificado) ✓
- **Usuários**: 4 (1 admin + 3 regulares) ✓

---

### 📈 PARTE 5: Queries SQL

Todas as 5 queries executadas com sucesso via `run_queries.py`:

#### ✅ Query 1: Todos os posts ordenados por data
```sql
SELECT * FROM blog_post ORDER BY data_postagem DESC;
```
**Resultado**: 3 posts (CRISPR, Relatividade, Exoplaneta) ✓

#### ✅ Query 2: Comentários de um post específico
```sql
SELECT * FROM blog_comment WHERE post_id = 2;
```
**Resultado**: 3 comentários do Post 2 ✓

#### ✅ Query 3: Comentários com info do post (JOIN)
```sql
SELECT c.id, c.autor_id, c.texto, c.data_postagem, p.titulo, p.data_postagem as post_date
FROM blog_comment c
JOIN blog_post p ON c.post_id = p.id
WHERE c.post_id = 2;
```
**Resultado**: 3 linhas com dados combinados ✓

#### ✅ Query 4: Posts em uma categoria (JOIN)
```sql
SELECT c.*, p.*
FROM blog_category c
JOIN blog_post_categorias pc ON c.id = pc.category_id
JOIN blog_post p ON pc.post_id = p.id
WHERE c.id = 1;
```
**Resultado**: 2 posts em Astronomia ✓

#### ✅ Query 5: Categorias com 2+ posts (GROUP BY)
```sql
SELECT c.id, c.nome, COUNT(pc.post_id) as total_posts
FROM blog_category c
JOIN blog_post_categorias pc ON c.id = pc.category_id
GROUP BY c.id, c.nome
HAVING COUNT(pc.post_id) >= 2;
```
**Resultado**: Astronomia (2) e Física (2) ✓

---

## ✅ CHECKLIST FINAL - ESPECIFICAÇÃO

### Funcionalidades
- ✅ CRUD completo de Posts funcionando
- ✅ Página 404 para posts/categorias inexistentes
- ✅ Página de confirmação de deleção
- ✅ Sistema de comentários funcionando
- ✅ Sistema de categorias funcionando
- ✅ Todos os links usando nomes de URLs (`{% url 'blog:...' %}`)
- ✅ Template base sendo usado em todos os templates
- ✅ Filtro `|safe` no conteúdo do post
- ✅ Filtro `|date` nas datas
- ✅ Comentários ordenados por mais recente primeiro

### Git
- ✅ 3 commits da Parte 1:
  1. `feat: views funcionais sem Django forms`
  2. `feat: views funcionais com Django forms`
  3. `feat: views com classes genéricas (CBV)`
- ✅ Branch `comments` criado e merged
- ✅ Branch `categories` criado e merged
- ✅ `.gitignore` com db.sqlite3 e __pycache__

### Dados
- ✅ 3 posts (1 sem comentários, 2 com múltiplas categorias)
- ✅ 4-6 comentários distribuídos (5 comentários criados)
- ✅ 3 categorias (Astronomia, Biologia, Física)
- ✅ Superusuário criado (admin/admin123)
- ✅ 2-3 usuários para comentários (joao, maria, pedro)

### Testes
- ✅ Todas as páginas carregam sem erro
- ✅ CRUD de posts funciona
- ✅ Comentários aparecem no post
- ✅ Categorias aparecem no post
- ✅ Listagem de categorias funciona
- ✅ Posts aparecem na página de categoria
- ✅ 5 queries SQL executam corretamente

---

## 🎯 Funcionalidades do Sistema

### Posts
- **Listar** todos os posts na página inicial
- **Visualizar** post completo com conteúdo HTML formatado
- **Criar** novo post via formulário
- **Editar** post existente
- **Deletar** post (com confirmação)
- Ver **categorias** associadas ao post
- Ver **comentários** do post

### Comentários
- **Adicionar** comentário a um post (requer login)
- Visualizar **autor** e **data** do comentário
- Comentários ordenados por **mais recentes primeiro**
- **Contador** de comentários por post

### Categorias
- **Listar** todas as categorias
- **Visualizar** posts de uma categoria específica
- Ver **quantidade** de posts por categoria
- Categorias exibidas como **badges** nos posts

### Admin
- Interface administrativa completa em `/admin/`
- Gerenciar Posts, Comentários e Categorias
- Busca e filtros configurados
- Criar e gerenciar usuários

---

## 🛠️ Tecnologias Utilizadas

- **Backend**: Django 4.2
- **Database**: SQLite
- **Frontend**: Bootstrap 5
- **Template Engine**: Django Templates
- **Authentication**: Django Auth System
- **Version Control**: Git

---

## 📋 Comandos Úteis

### Popular o banco de dados novamente
```bash
python populate_db.py
```

### Executar queries SQL de teste
```bash
python run_queries.py
```

### Criar um novo superusuário
```bash
python manage.py createsuperuser
```

### Acessar o shell do Django
```bash
python manage.py shell
```

### Ver histórico de commits
```bash
git log --oneline
```

### Ver branches
```bash
git branch -a
```

---

## 📝 Observações Importantes

1. **Como adicionar comentários** (IMPORTANTE):
   - Você **precisa estar logado** para comentar
   - **Passo 1**: Acesse http://127.0.0.1:8000/admin/
   - **Passo 2**: Faça login com um dos usuários:
     - `joao` / `pass123` OU
     - `maria` / `pass123` OU
     - `pedro` / `pass123`
   - **Passo 3**: Volte para a página do post (http://127.0.0.1:8000/)
   - **Passo 4**: Clique em um post e depois em "Adicionar Comentário"
   - ✅ Agora você pode comentar!

2. **Conteúdo HTML**: Os posts aceitam HTML no campo conteúdo. Use tags como `<h3>`, `<p>`, `<strong>`, `<em>`, `<ul>`, `<li>` para formatação.

3. **Banco de dados**: O arquivo `db.sqlite3` já contém os dados populados. Se quiser resetar, delete-o e execute:
   ```bash
   python manage.py migrate
   python manage.py createsuperuser
   python populate_db.py
   ```

4. **Categorias múltiplas**: Um post pode ter várias categorias associadas via Admin.

5. **Bootstrap**: Toda a estilização usa Bootstrap 5 via CDN, não há arquivos CSS adicionais.

---

## 🎓 Padrões Django Utilizados

- **Class-Based Views** (ListView, DetailView, CreateView, UpdateView, DeleteView)
- **ModelForms** com validação automática
- **Template Inheritance** (extends base.html)
- **URL Namespacing** (app_name = 'blog')
- **Related Names** para queries reversa
- **Meta Ordering** nos modelos
- **Login Required** decorator para autenticação
- **Admin Customization** (list_display, search_fields, list_filter)

---

## 🏆 Status do Projeto

**✅ PROJETO 100% COMPLETO**

Todas as especificações do documento `atividade.docx` foram implementadas com sucesso:
- ✅ Configuração inicial
- ✅ 3 versões de CRUD (função sem form → função com form → CBV)
- ✅ Sistema de comentários com branch
- ✅ Sistema de categorias com branch
- ✅ Banco populado com dados de teste
- ✅ Queries SQL testadas e funcionando
- ✅ Git workflow completo com commits adequados

**Desenvolvido em**: 26/11/2025
**Tempo de implementação**: ~2 horas
**Commits**: 5 commits conforme especificação
**Linhas de código**: 420+ insertions

---

## 📞 Suporte

Para questões sobre o projeto, consulte:
- Documentação Django: https://docs.djangoproject.com/en/4.2/
- Bootstrap 5: https://getbootstrap.com/docs/5.3/

---

**Projeto desenvolvido seguindo as especificações de `atividade.docx` ✨**
