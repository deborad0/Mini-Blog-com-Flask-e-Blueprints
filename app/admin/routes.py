from flask import request, redirect, url_for, render_template, current_app
from . import admin  # <- Certifique-se de que isso está presente

@admin.route('/', methods=['GET', 'POST'])
def admin_page():
    if request.method == 'POST':
        title = request.form['title']
        content = request.form['content']
        post = {'title': title, 'content': content}

        # Adiciona à lista em memória
        current_app.posts.append(post)
        
        # Salva no CSV
        from ..storage import append_post
        append_post(post)

        return redirect(url_for('main.index'))
    return render_template('admin.html')

from flask import flash

@admin.route('/delete/<int:index>', methods=['POST'])
def delete_post(index):
    try:
        # Remove do app.posts (memória)
        post = current_app.posts.pop(index)

        # Salva no CSV
        from ..storage import save_posts
        save_posts(current_app.posts)

        flash(f'Post "{post["title"]}" deletado com sucesso!', 'success')
    except IndexError:
        flash('Post não encontrado!', 'error')

    return redirect(url_for('main.index'))

@admin.route('/edit/<int:index>', methods=['GET', 'POST'])
def edit_post(index):
    from ..storage import save_posts
    post = current_app.posts[index]

    if request.method == 'POST':
        post['title'] = request.form['title']
        post['content'] = request.form['content']
        save_posts(current_app.posts)
        return redirect(url_for('main.index'))

    return render_template('admin.html', post=post, index=index)
