Saídas PWM: Modulando Potência e Intensidade
Em eletrônica digital, trabalhamos muito com sinais binários: 0 ou 1, ligado ou desligado, presença ou ausência de tensão.

Mas, e se você quiser mais do que apenas ligar ou desligar? Por exemplo, imagine acender uma lâmpada com metade da sua intensidade luminosa, ou aquecer uma carga com 35% da potência e depois ajustar para 85%. Como fazer isso com saídas digitais?

Esse controle mais detalhado é essencial no mundo real, onde a intensidade, velocidade e potência variam em várias aplicações, desde o brilho do seu celular até o controle de motores industriais.

Para isso, você vai usar uma técnica poderosa chamada PWM.

O que é PWM (Pulse Width Modulation)?
PWM significa Pulse Width Modulation, ou Modulação por Largura de Pulso. Essa técnica permite simular uma saída analógica utilizando uma saída digital.

Funciona assim: em vez de manter um pino ligado ou desligado constantemente, você o liga e desliga rapidamente, em uma frequência tão alta que o olho humano ou um sistema físico não percebem as mudanças. O que você percebe é o efeito médio dessa variação.

Esse efeito é controlado pela proporção de tempo em que o sinal fica ligado dentro de um ciclo, chamada de Duty Cycle.

Entendendo o Duty Cycle (Ciclo de Trabalho)
O Duty Cycle é a fração do tempo em que o sinal permanece ligado dentro de um período fixo, expressa em porcentagem.

0%: sinal sempre desligado, potência média zero.
25%: sinal ligado por 25% do tempo, desligado por 75%, potência média 25%.
50%: sinal ligado e desligado igualmente, potência média 50%.
100%: sinal sempre ligado, potência máxima.
Uma analogia simples: imagine uma torneira que só pode ficar totalmente aberta ou totalmente fechada. Para encher um balde com metade da vazão, você abriria a torneira por 1 segundo, fecharia por 1 segundo, e repetiria isso. O resultado médio é o mesmo que deixá-la aberta metade do tempo. O PWM funciona assim.

Figura 1 – Gráficos representando diferentes valores de duty cycle. Fonte: Elaborado pelo autor (2025).

Aplicação Prática: Controlando a Intensidade de um LED
Agora, vamos fazer um LED brilhar gradualmente e depois apagar suavemente, criando um efeito chamado fade ou pulsar.

Para isso, usaremos a classe PWM do módulo machine no MicroPython.

Código 1: Efeito de "Fade" no LED

import machine
import time

# Configura o pino 2 como saída PWM

pin_led = machine.Pin(2)
led_pwm = machine.PWM(pin_led)

# Define frequência do PWM para 1000 Hz (evita cintilação)

led_pwm.freq(1000)

# Duty Cycle varia de 0 (desligado) a 1023 (totalmente aceso)

while True: # Aumenta a intensidade gradativamente
for duty_cycle in range(1024):
led_pwm.duty(duty_cycle)
time.sleep_ms(1) # Pausa para o efeito ser visível
time.sleep_ms(200) # Diminui a intensidade gradativamente
for duty_cycle in range(1023, -1, -1):
led_pwm.duty(duty_cycle)
time.sleep_ms(1) # Pausa para o efeito ser visível
time.sleep_ms(200)

Análise do Código
machine.PWM(pin_led): inicializa o pino do LED com controle PWM.
led_pwm.freq(1000): define a frequência para 1000 Hz para evitar flickering.
led_pwm.duty(valor): define o Duty Cycle, variando de 0 a 1023 (resolução 10 bits).
O primeiro laço for aumenta o brilho do LED gradualmente.
O segundo laço for diminui o brilho até apagar o LED.
Figura 2 – Animação da simulação do efeito "fade" em um LED usando PWM. Fonte: Elaborado pelo autor (2025).

Figura 2 – Animação da simulação do efeito "fade" em um LED usando PWM. Fonte: Elaborado pelo autor (2025).

Controle Interativo: Usando um Potenciômetro
Para controlar o brilho do LED em tempo real, você pode usar um potenciômetro, que varia sua resistência ao girar o eixo.

Ligado ao pino ADC (Conversor Analógico-Digital) do ESP32, ele fornece um valor numérico que representa sua posição. Esse valor precisa ser convertido para o intervalo que o PWM entende.

O ADC do ESP32 usa 12 bits de resolução, variando de 0 a 4095, enquanto o PWM usa valores de 0 a 1023.

Então, é preciso mapear a faixa de entrada (0-4095) para a faixa de saída (0-1023). Por exemplo, uma leitura 2048 no ADC corresponde a aproximadamente 511 no PWM.

Figura 3 – Gráfico de mapeamento de valores ADC para PWM. Fonte: Elaborado pelo autor (2025).

Código 2: LED controlado por Potenciômetro

import machine
import time

# Configuração do LED com PWM

pin_led = machine.Pin(2)
led_pwm = machine.PWM(pin_led)
led_pwm.freq(1000)

# Configuração do Potenciômetro com ADC (pino 34)

pot_pin = machine.Pin(34)
adc = machine.ADC(pot_pin)
adc.atten(machine.ADC.ATTN_11DB) # Leitura até 3.3V

print("Gire o potenciômetro para controlar o brilho do LED.")

while True:
pot_valor = adc.read() # Lê valor do potenciômetro (0 a 4095)
duty_cycle_valor = pot_valor // 4 # Mapeia para escala PWM (0 a 1023)
led_pwm.duty(duty_cycle_valor) # Aplica Duty Cycle no LED
time.sleep_ms(50) # Pausa para processador não sobrecarregar

Análise do Mapeamento
A divisão inteira por 4 funciona porque a faixa do ADC (4096 níveis) é exatamente quatro vezes maior que a do PWM (1024 níveis). Assim, girando o potenciômetro, você controla o brilho do LED de forma suave e instantânea.

Figura 4 – Animação da simulação do controle de brilho do LED via potenciômetro. Fonte: Elaborado pelo autor (2025).

Figura 4 – Animação da simulação do controle de brilho do LED via potenciômetro. Fonte: Elaborado pelo autor (2025).

Link para projeto do Wokwi deste conteúdo

A Modulação por Largura de Pulso (PWM) permite controlar potência, intensidade e velocidade com alta precisão usando saídas digitais.
Ela é fundamental para conectar o mundo digital do código ao controle analógico do mundo físico, seja no brilho suave de um LED ou no controle preciso de motores.

Para Saber Mais
Se você quer aprofundar seu aprendizado e explorar aplicações práticas do PWM, confira esse projeto de um robô seguidor de linha:

Robotics #7: Programming a Line Following Robot with Python | by Athichart Tangpong | Medium
