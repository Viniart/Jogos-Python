# 🎮 Projetos em Python com Pygame

Este repositório contém **dois jogos simples desenvolvidos em Python 3.12 utilizando a biblioteca Pygame**.  
Os projetos foram criados com foco em aprendizado e prática de conceitos básicos de programação, como controle de eventos, colisões, movimentação e renderização gráfica.

--- 

## 🕹️ Jogos Incluídos

### 1. 🏓 Pong
Um clássico jogo de **Ping Pong (ou Pong)**, onde dois jogadores controlam raquetes e tentam rebater a bola.  
O primeiro a deixar a bola passar concede um ponto ao oponente.

**📸 Print do jogo:**  
*(adicione aqui uma imagem do jogo Pong rodando)*

#### 🎯 Regras básicas
- O **Jogador 1** usa as teclas **W (para subir)** e **S (para descer)**  
- O **Jogador 2** usa as setas **↑ (cima)** e **↓ (baixo)**  
- A bola rebate nas paredes e nas raquetes  
- Quando um jogador perde a bola, o adversário ganha 1 ponto

#### ⚙️ Estrutura principal
- `Raquete`: classe que controla o movimento e desenho das raquetes.  
- `Bola`: classe responsável pelo movimento, colisões e pontuação.  
- Loop principal gerencia eventos, atualizações e renderização da tela.

#### ▶️ Executar
```bash
python pong.py
````

---

### 2. 🎯 Acerte o Alvo

Um jogo simples de precisão e reflexo: clique sobre o alvo vermelho para marcar pontos!
A cada acerto, o alvo muda de posição aleatoriamente.

**📸 Print do jogo:**
*(adicione aqui uma imagem do jogo Acerte o Alvo rodando)*

#### 🧩 Regras básicas

* Clique com o **botão esquerdo do mouse** no alvo vermelho.
* Cada acerto soma **+1 ponto**.
* O alvo muda de lugar a cada acerto.

#### ⚙️ Estrutura principal

* Uso de eventos de clique (`MOUSEBUTTONDOWN`)
* Geração de coordenadas aleatórias (`random.randrange`)
* Atualização e exibição da pontuação em tempo real

#### ▶️ Executar

```bash
python acerte-alvo.py
```

---

## 🧠 Conceitos Aprendidos

* Inicialização e configuração do **Pygame**
* Manipulação de **eventos de teclado e mouse**
* Uso de **retângulos (`pygame.Rect`)** para colisões
* Controle de **FPS** com `pygame.time.Clock()`
* Exibição de **texto na tela** com `pygame.font`
* Lógica básica de **pontuação e reinício de jogo**

---

## 🛠️ Requisitos

* Python **3.12+**
* Pygame instalado:

```bash
pip install pygame
```

---

## 📂 Estrutura do Repositório

```
├── acerte-alvo.py    # Jogo "Acerte o Alvo"
├── pong.py           # Jogo "Pong"
└── README.md         # Este arquivo
```

---

## 💡 Sugestões de Melhoria

* Adicionar sons para colisões e pontuações
* Exibir placar final ao terminar a partida
* Criar menu inicial e opção de reiniciar jogo
* Adicionar limites de tempo ou pontuação máxima

---

## 👨‍💻 Autor

Desenvolvido com ❤️ em Python por Vinicio.

---
