
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QInputDialog, QWidget, QTextEdit, QLineEdit, QListWidget, QPushButton, QVBoxLayout, QHBoxLayout, QLabel
import json

#notes = {
#    'Название заметки' :
#    {
#        'текст' : 'Очень важный текст заметки',
#        'теги' : ['черновик', 'мысли']
#    }
#}

#with open('notes_data.json', 'w', encoding='UTF-8') as file:
#    json.dump(notes, file, ensure_ascii=False)

app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Умные заметки')
main_win.resize(900,600)
layout_v1 = QVBoxLayout()
layout_v2 = QVBoxLayout()
layout_h1 = QHBoxLayout()
layout_h2 = QHBoxLayout()
text_place = QTextEdit()

text_notes = QLabel('Список заметок')
notes_list = QListWidget()
create_note = QPushButton('Создать заметку')
delete_note = QPushButton('Удалить заметку')
save_note = QPushButton('Сохранить заметку')
text_tags_list = QLabel('Список тегов')
tags_list = QListWidget()
enter_tag = QLineEdit()
enter_tag.setPlaceholderText('Введите тег...')
add_to_note = QPushButton('Добавить к заметке')
remove_from_note = QPushButton('Открепить от заметки')
search_note_with_tag = QPushButton('Искать заметки по тегу')

layout_v1.addWidget(text_place)
layout_v2.addWidget(text_notes)
layout_v2.addWidget(notes_list)
layout_h1.addWidget(create_note)
layout_h1.addWidget(delete_note)
layout_v2.addLayout(layout_h1)
layout_v2.addWidget(save_note)
layout_v2.addWidget(text_tags_list)
layout_v2.addWidget(tags_list)
layout_v2.addWidget(enter_tag)
layout_h2.addWidget(add_to_note)
layout_h2.addWidget(remove_from_note)
layout_v2.addLayout(layout_h2)
layout_v2.addWidget(search_note_with_tag)





layout_main = QHBoxLayout()
layout_main.addLayout(layout_v1)
layout_main.addLayout(layout_v2)

def show_note():
    name = notes_list.selectedItems()[0].text()
    text_place.setText(notes[name]['текст'])
    tags_list.clear()
    tags_list.addItems(notes[name]['теги'])



notes_list.itemClicked.connect(show_note)

with open('notes_data.json', 'r', encoding='UTF-8') as file:
    notes = json.load(file)

notes_list.addItems(notes)
def add_note():
    note_name, ok = QInputDialog.getText(main_win, 'Добавить замтку', 'Название заметки:')
    if ok and note_name != '':
        notes[note_name] = {'текст' : '', 'теги' : []}
        notes_list.addItem(note_name)
        tags_list.addItems(notes[note_name]['теги'])
        text_place.clear()
        tags_list.clear()

        with open('notes_data.json', 'w', encoding='UTF-8') as file:
            json.dump(notes, file, ensure_ascii=False)
def del_note():

    if notes_list.selectedItems():
        key = notes_list.selectedItems()[0].text()
        del notes[key]
        notes_list.clear()
        text_place.clear()
        tags_list.clear()

        notes_list.addItems(notes)

        with open('notes_data.json', 'w', encoding='UTF-8') as file:
            json.dump(notes, file, ensure_ascii=False)
def sav_note():
    if notes_list.selectedItems():
        key = notes_list.selectedItems()[0].text()
        notes[key]['текст'] = text_place.toPlainText()
        with open('notes_data.json', 'w', encoding='UTF-8') as file:
            json.dump(notes, file, ensure_ascii=False)


create_note.clicked.connect(add_note)
delete_note.clicked.connect(del_note)
save_note.clicked.connect(sav_note)

def add_tag():
    if notes_list.selectedItems():
        key = notes_list.selectedItems()[0].text()
        tag = enter_tag.text()
        if not tag in notes[key]['теги']:
            notes[key]['теги'].append(tag)
            tags_list.addItem(tag)
            enter_tag.clear()
        with open('notes_data.json', 'w', encoding='UTF-8') as file:
            json.dump(notes, file, sort_keys=True)
    else:
        print('Заметка для добавления тега не выбрана!')
def del_tag():
    if tags_list.selectedItems():
        key = notes_list.selectedItems()[0].text()
        tag = tags_list.selectedItems()[0].text()
        if tag in notes[key]['теги']:
            notes[key]['теги'].remove(tag)
            tags_list.clear()
            tags_list.addItems(notes[key]['теги'])
            with open('notes_data.json', 'w', encoding='UTF-8') as file:
                json.dump(notes, file, sort_keys=True)
    else:
        print('Тег для удаления не выбран!')
def search_tag():
    tag = enter_tag.text()
    if search_note_with_tag.text() == 'Искать заметки по тегу' and tag:
        notes_filtered = {}
        for note in notes:
            if tag in notes[note]['теги']:
                notes_filtered[note] = notes[note]
        search_note_with_tag.setText('Сбросить поиск')
        notes_list.clear()
        tags_list.clear()
        notes_list.addItems(notes_filtered)
    elif search_note_with_tag.text() == 'Сбросить поиск':
        enter_tag.clear()
        notes_list.clear()
        tags_list.clear()
        notes_list.addItems(notes)
        search_note_with_tag.setText('Искать заметки по тегу')
    else:
        pass

search_note_with_tag.clicked.connect(search_tag)
add_to_note.clicked.connect(add_tag)
remove_from_note.clicked.connect(del_tag)



main_win.setLayout(layout_main)
main_win.show()
app.exec_()
