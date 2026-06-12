# Interactive contents sketch

A ideia aqui é simples, preciso criar uma forma de desenvolver conteúdos interativos
utilizando html, css, e javascript, que será utilizado dentro do conteúdo do curso
que é feito dentro da plataforma moodle.

A ideia é utilizar um _iframe_ dentro do moodle, que irá carregar os conteúdos
interativos, e que será mantidos de forma separada ao conteúdo do mooodle.

Então precisamos colocar algumas diretrizes para esse desenvolvimento

## O _Iframe_

O conteúdo do iframe deve ser pensado no formato _mobile first_, pois a maior
parte do acesso vem de usuários móveis. E depois, pensar no tamanho padrão para
caber na tela do pc, tamanho padrão que não necessite de rolagem

## Design

O design do "corpo" do _iframe_ deve ser compativel com o design do site, que
está na image ./assets/design.png

## o conteudo

O conteúdo em si será baseado nos textos do curso, que são de sistemas embarcados
e inteligencia artificial.

### Status dos Conteúdos
- **Módulo: Sistemas Embarcados**:
    - [x] [01. Semáforo (FSM)](../src/01-traffic-light/index.html)
    - [x] [02. Saídas PWM (Duty Cycle)](../src/02-pwm-led/index.html)
    - [x] [03. Análise de Onda PWM (Waveform)](../src/03-pwm-waveform/index.html)
- **Módulo: Inteligência Artificial**:
    - [ ] Visualizações de redes neurais simples.

## Laboratório de Testes (Test Lab)
Para validar os conteúdos em um ambiente simulado (Moodle), utilize o **Test Lab**:
1. Navegue até `test_lab/`.
2. Execute `python3 server.py`.
3. Acesse `http://localhost:8000/test_lab/index.html`.

Para os conteúdos de sistemas embarcados, haverão especie de "simulações" a serem
feitas, mas que devem ser correspondentes apenas de forma visual, para que o conteúdo
seja leve de ser carregado

Para a parte de inteligencia artificial, a mesma coisa, sempre prezando por conteúdos
leves e rápidos

## O prompt

Para o desenvolvimento desses conteúdos, será utilizado ferramentas de inteligencia
artifical, que precisaram de todas as informações de contexto sobre o iframe e
conteúdo, para desenvolver novos

É necessário que o prompt tenha um resultado deterministico, ou seja, seja o mais
constante possível
