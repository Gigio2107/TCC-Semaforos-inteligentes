1. Introdução

Este projeto implementa um sistema de semáforos inteligentes utilizando visão computacional e um Arduino.
A lógica funciona da seguinte forma:

A câmera captura imagens da via. 

O script em Python detecta veículos utilizando YOLOv8.

O sistema calcula automaticamente o tempo do sinal verde.

Os tempos são enviados por porta serial ao Arduino.

O Arduino aciona os LEDs do semáforo (verde, amarelo e vermelho).

2. Requisitos
Hardware

Arduino (Uno, Nano ou similar).

LEDs e resistores ligados aos seguintes pinos:

Verde → pino 2

Amarelo → pino 3

Vermelho → pino 4

Cabo USB para comunicação entre Arduino e computador.

Câmera IP ou USB que forneça imagem via URL.

Software (já previamente instalado pelo usuário)

Python configurado com as bibliotecas necessárias.

Arduino IDE apenas para enviar o código .ino para a placa.
(Nenhum passo de instalação é descrito, conforme solicitado).

4. Como executar o programa

Certifique-se de que o Arduino está conectado e com o código semaforo.ino carregado.

Confirme que a câmera está funcionando e que a URL configurada retorna uma imagem.

Abra o terminal na pasta do projeto (normalmente /python).

Execute o programa com:

python semaforo_yolo.py


A aplicação iniciará automaticamente o ciclo do semáforo:

Liga o vermelho enquanto coleta imagens.

Detecta veículos na via principal.

Calcula o tempo do verde dinamicamente.

Envia comandos ao Arduino para alterar o sinal.

Para encerrar

Pressione ESC na janela de vídeo.

5. Manual do Usuário
O que o usuário visualiza

O vídeo em tempo real da câmera.

Quadrados verdes indicando veículos detectados.

Informações na tela:

Número de veículos detectados.

Tempo calculado de verde da via principal.

Tempo de verde da via secundária.

Operação

O sistema é totalmente automático.

Quanto mais veículos na via principal, maior o tempo de verde.

A troca de sinais ocorre sem intervenção do usuário.

O Arduino executa os comandos enviados pelo programa:

vermelho-5
verde-8
amarelo-2

Encerramento

Pressione ESC para sair.

Feche a janela para finalizar a captura.

----------

Video explicando funcionamento: 
https://drive.google.com/file/d/16t3j5J8ps7l_HaAvcCKfjh4xKlVbX5lu/view?usp=sharing
