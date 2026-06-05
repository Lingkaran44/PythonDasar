import PySimpleGUI as sg

layout = [[sg.Button('klik saya')]]

Window = sg.Window('contoh program PySimpleGUI', layout)

while True:
    event, values = Window.read()
    if event == sg.WINDOW_CLOSED:
        break
    elif event == 'klik saya':
        print('Tombol diklik')

Window.close()