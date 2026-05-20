class TextDocument:
    def __init__(self, content):
        self.content = content


class Memento:
    def __init__(self, document_state):
        self.state = document_state


class TextEditor:
    def __init__(self):
        self.document = None
        self.history = []

    def set_document(self, document):
        self.document = document

    def type_text(self, text):
        self.history.append(Memento(TextDocument(self.document.content)))
        self.document.content += text

    def save(self):
        self.history.append(Memento(TextDocument(self.document.content)))
        print("Snapshot saved successfully.")

    def undo(self):
        if not self.history:
            print("History is empty. Nothing to undo.")
            return
        memento = self.history.pop()
        self.document.content = memento.state.content
        print("Undo completed.")


if __name__ == "__main__":
    doc = TextDocument("Initial text. ")
    editor = TextEditor()
    editor.set_document(doc)

    print("Current text:", doc.content)

    editor.type_text("First edit. ")
    print("After first edit:", doc.content)

    editor.type_text("Second edit. ")
    print("After second edit:", doc.content)

    editor.undo()
    print("After undo:", doc.content)

    editor.undo()
    print("After second undo:", doc.content)