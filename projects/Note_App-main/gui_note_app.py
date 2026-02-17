import sys

from PySide6.QtCore import QSize, Qt
from PySide6.QtWidgets import (QApplication, QMainWindow, QPushButton
                               ,QLabel,QListWidget,QLineEdit,QVBoxLayout,
                               QHBoxLayout,QWidget,QTextEdit,QMessageBox)
import uuid


class NoteManger():
    def __init__(self):
        self.note_list = [{"id":"fadf5006-4af0-4b1d-b991-88d923016b33","title":"text1","description":"description texting1"},
                          {"id":"150081d4-23bc-4547-ae01-7e1e86fc53bb","title":"text2","description":"description texting2"}]

    
    def add_note(self,title,description):
        self.note_object = {"id":str(uuid.uuid4()),"title":title,"description":description}
        self.note_list.append(self.note_object)
    def delete_note(self,id):
        self.note_list = [note_item for note_item in self.note_list if note_item["id"] != id]
        pass
    def update_note(self,id,title,description):
        for note_item in self.note_list:
            if note_item["id"] == id:
                note_item["title"] = title
                note_item["description"] = description
        pass
    def get_note_by_id(self,id):
        for note_item in self.note_list:
            if note_item["id"] == id:
                return note_item
    def get_note_list(self):
        return self.note_list



# Subclass QMainWindow to customize your application's main window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.note_manger = NoteManger()
        self.setWindowTitle("Note App")
        self.setFixedSize(QSize(700,600))
        self.create_widget()
        self.setup_layout()
        self.setup_connection()
        self.reload_note_list()


    def reload_note_list(self):
        self.note_list_widget.clear()
        for note_item in self.note_manger.get_note_list():
            self.note_list_widget.addItem(note_item["title"])

    def create_widget(self):
        self.note_list_label = QLabel("Note label")
        self.note_list_widget = QListWidget()

        self.note_form_label = QLabel("Form label")
        self.note_form_title_entry = QLineEdit()
        self.note_form_title_entry.setPlaceholderText("Enter your note title:")
        self.note_form_description_entry = QTextEdit()
        self.note_form_description_entry.setPlaceholderText("Enter your note description:")

        self.note_form_add_btn = QPushButton(text="Add Note")
        self.note_form_update_btn = QPushButton(text="Update Note")
        self.note_form_delete_btn = QPushButton(text="Delete Note")
        self.note_form_clear_btn = QPushButton(text="Clear Selection")

    def setup_layout(self):
        
        left_layout = QVBoxLayout()
        left_layout.addWidget(self.note_list_label)
        left_layout.addWidget(self.note_list_widget)
        
        left_widget = QWidget()
        left_widget.setLayout(left_layout)



        right_layout = QVBoxLayout()
        right_layout.addWidget(self.note_form_label)
        right_layout.addWidget(self.note_form_title_entry)
        right_layout.addWidget(self.note_form_description_entry)
        right_layout.addWidget(self.note_form_add_btn)
        right_layout.addWidget(self.note_form_update_btn)
        right_layout.addWidget(self.note_form_delete_btn)
        right_layout.addWidget(self.note_form_clear_btn)
        right_widget = QWidget()
        right_widget.setLayout(right_layout)



        main_layout = QHBoxLayout()
        main_layout.addWidget(left_widget)
        main_layout.addWidget(right_widget)

        main_widget = QWidget()
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)
        pass



    def setup_connection(self):
        self.note_form_add_btn.clicked.connect(self.add_note)
        self.note_form_update_btn.clicked.connect(self.update_note)
        self.note_form_delete_btn.clicked.connect(self.delete_note)
        self.note_form_clear_btn.clicked.connect(self.clear_selection)
        pass
    def add_note(self):
        title = self.note_form_title_entry.text()
        description = self.note_form_description_entry.toPlainText()
        if not(len(title) > 0 and len(description) > 0):
               
            dlg = QMessageBox(self)

            dlg.setWindowTitle("Entry Error")

            dlg.setText("Title or Description cannot be empty")

            dlg.exec()

            return 

        self.note_manger.add_note(title,description)
        self.reload_note_list()
    
    def update_note(self):
        print("updated")
    def delete_note(self):
        self.note_manager
        print("deleted")
    def clear_selection(self):
        print("cleared")
app = QApplication(sys.argv)

window = MainWindow()
window.show()

app.exec()


