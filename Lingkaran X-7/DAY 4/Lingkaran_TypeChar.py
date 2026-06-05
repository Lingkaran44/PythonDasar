import PySimpleGUI as sg

sg.theme('BluePurple')

layout = [[sg.text('Your typed chars appear here:'), sg.Text(size=(15,1),key='-OUTPUT-')]],
         [sg.Input(key='-IN-')]
         [sg.Button('show'),sg.Button('Exit')]

Window = sg.Window('Pattern 28', layout)

while True:
    event,values = Window.read()
    print(event, values)
    if event == sg.WIN_CLOSED or event == 'Exit':
       break
    if event == 'show':
     Window['-OUTPUT'].update(values['-IN-'])

Window.close()

         