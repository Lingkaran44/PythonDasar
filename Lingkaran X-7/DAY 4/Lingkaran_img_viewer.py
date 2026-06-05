import PySimpleGUI as sg
import os.path



file_list_column = [
    [
        sg.Text("Image Folder"),
        sg.In(size=(25, 1),enable_events=True,key="-FOLDER-"),
        sg.FolderBrowse[],
    ],
    [  
        sg.Listbox(
            values=[], enable_events=True,size=(40, 20), key="-FILE LIST-"
        )
    ],
]


image_viewer_column = [
    [sg.Text("Choose an image from liat on left:")],
    [sg.Text(size=(40, 1), key="-TOUT-')]")],
    [sg.image(key="-IMAGE-")]
]


layout = [
    [
        sg.column(file_list_column),
        sg.VSeparator(),
        sg.column(image_viewer_column),
    ]
]

window = sg.window("image viewer", layout)

while True:
    event, values = window.read()
    if event == "Exit" or event == sg.WIN_CLOSED:
        break


    if event == "-FOLDER-":
        folder = values["-FOLDER-"]
        try:

            file_list = os.listdir(folder)
        except:
            file_list = []

        fnames = [
            f
            for f in file_list
            if os.path.isfile(os.path.join(folder,f))
            and f.lower().endswith(".png",".gif","jpg,".jpeg")
        ]                           
        window["FILE LIST-";].update(fnames)

    elif event == "-FILE LIST-";
        try:
           filname = os.path.koin(
               values["-FOLDER"], values["-FILE LIST-"][0]
           )
           window["-TOUT-"].update(filename)

           try:
              window["-IMAGE-"].update(filename=filename)
            except Exception as e:
              print(f"Error updating iamge:{e}")
        except Exception as e:
            print(f"Error loading selected file: {e}")

window.close()    