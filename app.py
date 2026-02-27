from playwright.sync_api import sync_playwright  
import pyautogui as pg
from time import sleep
import pyperclip

pg.PAUSE = 1

# Informações de login
user = pg.prompt(
    text='Digite seu nome',
    title='Informações de login')

password = pg.password(
    text='Digite sua senha',
    title='Informações obrigatórias',
    mask='*')

comentario = 'Excelente postagem!'

def write_pro(txt):
    pyperclip.copy(txt)
    pg.hotkey('ctrl', 'v')

with sync_playwright() as p: 
    browser = p.chromium.launch(headless=False)
    context = browser.new_context( 
        viewport={"width": 1920, "height": 1080},  
        accept_downloads=True,  
        locale="pt-BR", 
    )

    page = context.new_page()
    page.goto('https://instaclone-devaprender.netlify.app/',wait_until='domcontentloaded')
    sleep(1.5)

    # Login
    pg.press('tab')
    write_pro(user)
    sleep(1.5)
    pg.press('tab')
    write_pro(password)
    sleep(1.5)
    pg.press('tab')
    pg.press('enter')
    sleep(5)
    # Curtindo postagem
    like = pg.locateCenterOnScreen('like.png')
    if like:
        pg.click(like,duration=2)
    sleep(1.5)

    # Comentando postagem
    pg.press('tab')
    pg.press('enter')
    write_pro(comentario)
    sleep(3)
    pg.press('enter')
    sleep(7)
    browser.close()
