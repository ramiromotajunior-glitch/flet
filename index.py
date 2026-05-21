import flet as ft

def main(page: ft.Page):
   def clicar(e):
      texto.value =  "App Flet"
      page.update()
    
   texto = ft.Text("usando o flet")
   butao = ft.ElevatedButton("clique aqui",on_click=clicar)

   page.add(texto, butao)


ft.app(target=main)
   

