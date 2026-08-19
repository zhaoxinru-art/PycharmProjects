# app.py
import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, TextAreaField, SubmitField, SelectField
from wtforms.validators import DataRequired, NumberRange
from flask_wtf.file import FileField, FileAllowed
from werkzeug.utils import secure_filename


# ======== 应用初始化 ========
app = Flask(__name__)

app.config.update({
    'SECRET_KEY': 'your-secret-key',
    'SQLALCHEMY_DATABASE_URI': 'mysql+pymysql://root:1234@localhost/bit',
    'SQLALCHEMY_TRACK_MODIFICATIONS': False,
    'BOOTSTRAP_SERVE_LOCAL': True,
    'UPLOAD_FOLDER': os.path.join(app.root_path, 'static/images'),
    'ALLOWED_EXTENSIONS': {'png', 'jpg', 'jpeg', 'gif'}
})

bootstrap = Bootstrap5(app)
db = SQLAlchemy(app)



# ======== 数据模型 ========
class Flower(db.Model):
    __tablename__ = 'Flower'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50))
    description = db.Column(db.Text)
    image_path = db.Column(db.String(200))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# ======== 表单类 ========
class FlowerForm(FlaskForm):
    name = StringField('花卉名称', validators=[DataRequired()])
    price = FloatField('价格', validators=[DataRequired(), NumberRange(min=0)])
    category = SelectField('类别', choices=[
        ('室内植物', '室内植物'),
        ('室外花卉', '室外花卉'),
        ('多肉植物', '多肉植物'),
        ('观赏树木', '观赏树木')
    ])
    description = TextAreaField('描述')
    image = FileField('上传图片', validators=[
        FileAllowed(app.config['ALLOWED_EXTENSIONS'], '仅支持图片文件!')
    ])
    submit = SubmitField('提交')


class SearchForm(FlaskForm):
    keyword = StringField('关键词')
    min_price = FloatField('最低价格')
    max_price = FloatField('最高价格')
    category = SelectField('类别', choices=[
        ('全部', '全部'),
        ('室内植物', '室内植物'),
        ('室外花卉', '室外花卉'),
        ('多肉植物', '多肉植物'),
        ('观赏树木', '观赏树木')
    ])
    submit = SubmitField('搜索')


# ======== 工具函数 ========
def save_uploaded_file(file):
    if file and '.' in file.filename:
        ext = file.filename.rsplit('.', 1)[1].lower()
        filename = f"{datetime.now().strftime('%Y%m%d%H%M%S')}.{ext}"
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(save_path)
        return filename
    return None


# ======== 路由配置 ========
@app.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    flowers = Flower.query.order_by(Flower.created_at.desc()).paginate(page=page, per_page=6)
    return render_template('index.html', flowers=flowers)


@app.route('/add', methods=['GET', 'POST'])
def add_flower():
    form = FlowerForm()
    if form.validate_on_submit():
        filename = save_uploaded_file(form.image.data)
        if filename:
            flower = Flower(
                name=form.name.data,
                price=form.price.data,
                category=form.category.data,
                description=form.description.data,
                image_path=filename
            )
            db.session.add(flower)
            db.session.commit()
            flash('花卉添加成功!', 'success')
            return redirect(url_for('index'))
        flash('请选择有效的图片文件', 'danger')
    return render_template('edit.html', form=form, title='添加花卉')


@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_flower(id):
    flower = Flower.query.get_or_404(id)
    form = FlowerForm(obj=flower)

    if form.validate_on_submit():
        if form.image.data:
            new_filename = save_uploaded_file(form.image.data)
            if new_filename:
                old_file = os.path.join(app.config['UPLOAD_FOLDER'], flower.image_path)
                if os.path.exists(old_file):
                    os.remove(old_file)
                flower.image_path = new_filename

        flower.name = form.name.data
        flower.price = form.price.data
        flower.category = form.category.data
        flower.description = form.description.data

        db.session.commit()
        flash('花卉信息已更新!', 'success')
        return redirect(url_for('index'))

    return render_template('edit.html', form=form, title='编辑花卉', flower=flower)


@app.route('/delete/<int:id>')
def delete_flower(id):
    flower = Flower.query.get_or_404(id)
    if flower.image_path:
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], flower.image_path)
        if os.path.exists(file_path):
            os.remove(file_path)

    db.session.delete(flower)
    db.session.commit()
    flash('花卉已删除!', 'success')
    return redirect(url_for('index'))

@app.route('/search', methods=['GET', 'POST'])
def search():
    form = SearchForm()
    results = []

    if form.validate_on_submit():
        query = Flower.query

        if form.keyword.data:
            query = query.filter(Flower.name.contains(form.keyword.data))
        if form.min_price.data:
            query = query.filter(Flower.price >= form.min_price.data)
        if form.max_price.data:
            query = query.filter(Flower.price <= form.max_price.data)
        if form.category.data != '全部':
            query = query.filter(Flower.category == form.category.data)

        results = query.order_by(Flower.price.asc()).all()

    return render_template('search.html', form=form, results=results)


# ======== 初始化应用 ========
with app.app_context():
    db.create_all()
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])

if __name__ == '__main__':
    app.run(debug=True)

