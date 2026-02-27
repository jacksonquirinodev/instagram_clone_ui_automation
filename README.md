🚀 Instagram Clone UI Automation

📌 Sobre o projeto

Este projeto consiste em uma automação híbrida de navegador e interface gráfica desenvolvida em Python.

A aplicação realiza login, curte e comenta automaticamente em uma página clone do Instagram, utilizando técnicas de automação de UI.

⚠️ Projeto desenvolvido exclusivamente para fins educacionais, em ambiente de testes (clone).

🛠️ Tecnologias utilizadas

-Python 3.x

-Playwright (controle do navegador)

-PyAutoGUI (interação com teclado e mouse)

-Pyperclip (manipulação da área de transferência)

⚙️ Como funciona

A automação executa os seguintes passos:

-Solicita usuário e senha via prompt.

-Abre o navegador com Playwright.

-Acessa a página clone do Instagram.

-Realiza login simulando ações de teclado.

-Localiza o botão de curtir via reconhecimento de imagem (like.png).

-Realiza a curtida.

-Insere automaticamente um comentário na postagem.

-O projeto utiliza uma abordagem híbrida:

-Automação de navegador (DOM + viewport)

-Automação visual baseada em reconhecimento de imagem

📂 Estrutura do projeto
instagram_clone_ui_automation/

├── app.py

├── like.png

├── requirements.txt

├── .gitignore

└── README.md

📦 Instalação e execução

1️⃣ Clone o repositório

git clone https://github.com/seu-usuario/instagram_clone_ui_automation.git

2️⃣ Crie e ative um ambiente virtual

Windows:

python -m venv venv
venv\Scripts\activate

Linux / Mac:

python3 -m venv venv

source venv/bin/activate

3️⃣ Instale as dependências

pip install -r requirements.txt

4️⃣ Instale os navegadores do Playwright

playwright install

5️⃣ Execute o projeto

python app.py

🎯 Objetivo do projeto

Este projeto foi desenvolvido para praticar:

-Automação de interface gráfica (UI Automation)

-Simulação de interações humanas (mouse e teclado)

-Integração entre automação visual e automação de navegador

-Controle programático de aplicações web

🧠 Conceitos aplicados

-Manipulação de viewport

-Reconhecimento de imagem em tela

-Simulação de atalhos de teclado

-Estratégias de automação híbrida

-Controle de fluxo com delays estratégicos