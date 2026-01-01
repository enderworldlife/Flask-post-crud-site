from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

#Data base
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///blog.db' #мы тут даем название базе данных
db = SQLAlchemy(app) #это наша база данных

# flask --app main shell
# from main import db
# db.create_all()

class Article(db.Model): #класс Артиклы типо записи, то есть у нас есть класс артиклы и мы внутри водим якобы типо что это типо наша база данных и типо модели
    id = db.Column(db.Integer, primary_key = True) #примари кей не надо указывать, ставится автоматически
    name = db.Column(db.String, nullable=False) #нуллэйбл фолс типо не может быть пустым или может быть хз короче
    text = db.Column(db.String, nullable=False) #
    date = db.Column(db.DateTime, default=datetime.utcnow) #типо мы импортировали дейттайм и корчое тоже мы туда не ничего не водим но по дефолту туда будет ставится дата и время ютс сейчас
    def __repr__(self): #хз
        return '<Article %r>' % self.id #бля я хз что тут
    
class User(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    user_name = db.Column(db.String, nullable=True)
    user_password = db.Column(db.String, nullable=True)
#мы импортируем базу данных из этого файла и он у нас скорее всего назван main
# flask --app main shell вот так мы запускаем фласк шелл. фласк --название нашего приложения и название текущего файла и шелл

# дальше после того как мы открыли фласк шелл мы импортируем то есть: from main import db {,"class name" навернок можно из бд опр класс передать} это значит из текущего файла мы испортируем базу данных
# db.create_all() база данных создаем все
# после этого появляется наш файл с базой данных

#db.drop_all() это удаление
#db.create_all()
#


#pages
@app.route('/')
@app.route('/home')
def index():
    return render_template("pages/index.html")
@app.route('/about')
def about():
    return render_template("pages/about.html")


#post
@app.route('/create-post', methods=['POST', 'GET']) #у нас должен быть после адреса через запятой метод, это пост или гет
def createPost(): #нам не обязательно тут что то принимать так как мы запросом выведим данные методом пост и гет которые прописаны внутри роута
    if request.method == "POST": #рекуест типо запрос и мы тут типо запрашиваем метод
        name = request.form['name'] #а тут мы запрашиваем типо формочку но форма у нас хранится в виде массива и поэтому обращаемся к названию или айди
        text = request.form['text']
        post = Article(name=name,text=text) #пост это то что мы загрузим а класс(переменные) это как бы фильтр проходит
        try:
            db.session.add(post) #Добавляем
            db.session.commit() #Сохраняем
            return render_template("pages/index.html")
        except:
            return ("Error of creating a post")

    else:
        return render_template("post/create-post.html") #типо если наш на запрос о методе не равна к посту что значит со страницы мы ничего не отправляем то мы в странице создать пост а вдруг если это приравнивается к посут то у нас срабатывает условие сверху
@app.route('/posts') 
def post():
    posts = Article.query.order_by(Article.date.desc()).all() #слушай тут очень просто мы тут создали переменную посты и он у нас по идее должен быть массивом, 
    # и чекай этот посты равно к тому что класс обьекта базы данных и мы как бы вытаскиваем из него данные и но какой именно? типо можно ордер бай сортируем и пишем в скобки сам элемент а потом мы пишем типо все типо олл и скобки хз зачем
    # и видишь в после ордер бай там через точку деск и скобки это короче типо сортировка наоборот
    return render_template("post/posts.html", posts=posts) #и вот этот наш типо посты мы через ретерн передаем в хтмл сторону
@app.route('/post/<int:id>') #сюда приходят по руту с айди уже так как в хтмл это ну типо пост/123 и естественно кажется что именно сюда приходят первые данные из хтмл
def postDetail(id): #я думаю наверное что нам айди тут приходит сверху 
    #ну тут уже все ясно помнишь как мы открывали эту страницу через поле поиска в браузере и там писали имя и еще что то и мы открывали якобы страницу и то что типо туда мы ввели видели еще и в странице
    # ну тут знаешь что мы делаем? короче значит так как мы в странице отсылаем себя в эту страницу мы туда ввели айди то есть так мы получаем айди 
    # и вот так как мы получили айди у нас есть данное о котором мы можем знать что это за элемент
    post = Article.query.get(id) #тут тоже самое класс и куери типо вытаскиваем и гет поулчаем и получаем мы айди
    return render_template("post/post-detail.html", post=post)
@app.route('/post_delete/<int:id>') 
def postDelete(id):
    post = Article.query.get_or_404(id)
    try:
        db.session.delete(post)
        db.session.commit()
        return redirect("/posts")
    except:
        return "Пост не удаляется"
@app.route('/post_edit/<int:id>', methods=['POST', 'GET']) 
def postEdit(id):
    post = Article.query.get(id)
    if request.method == 'POST':
        post.name = request.form['name']
        post.text = request.form['text']
        try:
            db.session.commit()
            return redirect('/posts')
        except:
            return "Didnt change"
    return render_template("post/post-edit.html", post=post)
        
#user


@app.route('/register', methods=['POST', 'GET']) 
def register():
    if request.method == "POST":
        user_name = request.form['user_name']
        user_password = request.form['user_password']
        user = User(user_name=user_name,user_password=user_password)
        try:
            db.session.add(user)
            db.session.commit()
            return render_template("pages/index.html")
        except:
            return "Failed to register"
    return render_template("user/register.html")

@app.route('/login', methods=['POST', 'GET']) 
def login():

    return render_template("user/login.html")

@app.route('/users') 
def users():
    users = User.query.order_by(User.id).all()
    return render_template("user/users.html", users=users)




















if __name__ == "__main__":
    app.run(debug=True)










