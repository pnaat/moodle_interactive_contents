# Visualização de Onda PWM

Esta simulação permite a análise técnica da forma de onda PWM, inspirada em gráficos de osciloscópio.

## Conceitos Abordados
- **Amplitude e Tempo**: Eixos fundamentais de um sinal elétrico.
- **Duty Cycle Variável**: Observação de como a largura do pulso de 3.3V altera a percepção do sistema.
- **Tensão Média (Vavg)**: Visualização da linha de tensão média resultante da integração do sinal digital.

## Funcionamento
- O aluno desliza o controle para alterar o Duty Cycle.
- A onda azul (digital) e a linha tracejada vermelha (média) se ajustam em tempo real.
- O cálculo da tensão média (`Vcc * Duty`) é exibido numericamente.
