from flask import Flask, render_template, request, redirect, url_for

# Создаем экземпляр Flask-приложения
app = Flask(__name__)

# Словарь для хранения заметок (ключ: заголовок, значение: текст)
# В реальном приложении это была бы база данных.
notes_dict = {
    "Первая заметка": "Это мой первый опыт работы с Flask!",
    "Вторая заметка": "Наследование шаблонов Jinja2 делает код чище."
}

# Маршрут для главной страницы ('/')
@app.route('/')
def blog():
    """
    Отображает страницу блога.
    """
    # Рендерим HTML-шаблон 'blog.html'
    return render_template('blog.html')

# Маршрут для страницы "Дневник программиста" ('/notes')
@app.route('/notes', methods=['GET', 'POST'])
def notes():
    """
    Отображает страницу дневника и обрабатывает добавление новых записей.
    """
    global notes_dict # Используем глобальный словарь

    if request.method == 'POST':
        # Обработка данных формы
        title = request.form.get('title')
        content = request.form.get('content')

        if title and content: # Проверяем, что поля не пустые
            # Добавляем новую заметку в словарь
            notes_dict[title] = content
            # Перенаправляем на ту же страницу, чтобы избежать повторной отправки формы при обновлении
            return redirect(url_for('notes'))

    # Если GET-запрос или после добавления (redirect), отображаем страницу
    # Передаем словарь заметок в шаблон
    return render_template('notes.html', notes=notes_dict)

# Проверяем, что скрипт запущен напрямую (а не импортирован)
if __name__ == '__main__':
    # Запускаем веб-сервер Flask в режиме отладки (debug=True)
    # Внимание: debug=True не следует использовать в продакшене!
    app.run(debug=True)