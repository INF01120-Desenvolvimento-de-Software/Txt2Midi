# Gerador Musical

Trabalho prático da disciplina INF01120 — Desenvolvimento de Software. A aplicação utiliza algumas bibliotecas da linguagem python para converter texto em um arquivo MIDI e possui um player para ouvir a música gerada.

## Integrantes

- João Walter Backes Nunes
- Guilherme Souza dos Santos
- Guilherme Bierhals Touchtenhagen

## Requisitos

- Python 3.12
- [pygame]
- [mido]
- [python-rtmidi]
- [tkinter]

## Executar

> Abra o terminal na pasta raiz do projeto.
> É necessário ter o Python 3.12 instalado.

### Windows (PowerShell)

1. Confira se o Python está instalado:

```powershell
python --version
```

2. Crie e ative o ambiente virtual:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

3. Instale as dependências:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

4. Execute:

```powershell
python main.py
```

### Linux (Ubuntu/Debian)

1. Confira se o Python está instalado e instale os pacotes complementares:

```bash
python3 --version
sudo apt update
sudo apt install -y python3-venv python3-pip python3-tk \
    build-essential pkg-config libasound2-dev libjack-dev
```

2. Crie e ative o ambiente virtual:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Instale as dependências:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

4. Execute:

```bash
python main.py
```

### Testes

Com o ambiente virtual ativo, na raiz do projeto:

```bash
python -m unittest discover
```

## Como usar

A aplicação é dividida em 3 telas: Tela Inicial, Tela de Edição e Tela de Play

Na Tela Inicial temos apenas a logo e um botão para começar a utilizar o Software. Ao clicar neste botão você irá para a tela de edição.

Na Tela de Edição é possível inserir o texto desejado na caixa de texto, selecionar o BPM através de um slider além de configurar cada uma das vozes, basta selecionar a voz através do DropDown e ajustar nos slides. É possível alterar algumas configurações iniciais, como instrumento, oitava e também o volume de cada uma das vozes.

Caso queira importar um arquivo txt ou salvar o seu texto criado na caixa de texto, existem dois botões "Salvar Txt" e "Importar Txt" em que você é possibilitado de fazer ambas essas funções. Mas se quer ver o resultado da música, basta clicar no botão "Gerar" que você será transferido para a tela de play.

Na Tela de Play, você poderá escutar a música gerada ao clicar o botão play, podendo pausar ou reiniciar a música do zero através do botão reset. Também foi implementada a função de exportar o arquivo MIDI, através do botão "Salvar MIDI", disponibilizado na tela de play também. Caso queira voltar e editar a música, também está disponível um botão de "Editar", que retorna a Tela de Edição.

## Mapeamento de caracteres

O texto é lido caractere por caractere, da esquerda para a direita, e cada caractere é transformado em uma ação musical. **Maiúsculas e minúsculas fazem diferença.** Caracteres que não aparecem nas tabelas abaixo caem na regra de "repetir nota ou pausar".

### Linhas e vozes

Cada linha do texto é uma voz independente, tocada ao mesmo tempo que as outras (polifonia). A quebra de linha apenas separa as vozes e não produz som.

| Linha | Voz | Instrumento inicial | Oitava base | Volume inicial |
| ----- | --- | ------------------- | ----------- | -------------- |
| 1ª    | 0   | Cravo               | 6           | 100            |
| 2ª    | 1   | Órgão de Tubos      | 5           | 80             |
| 3ª    | 2   | Piano               | 4           | 60             |
| 4ª    | 3   | Fagote              | 3           | 40             |

Os valores iniciais de instrumento, oitava e volume podem ser alterados na Tela de Edição. O BPM inicial (padrão 120) também é configurado lá e vale para a música inteira.

- A partir da 5ª linha o ciclo se repete: a 5ª linha segue as configurações da Voz 0 e é tocada **depois** do conteúdo da 1ª linha, a 6ª na Voz 1, e assim por diante.
- Uma linha vazia também ocupa uma voz (fica em silêncio).

### Atraso de entrada: `[n]`

Se uma linha começar com um número inteiro entre colchetes, como `[4]`, a voz espera `n` tempos (beats) em silêncio antes de começar. Isso permite entradas sucessivas, como em uma fuga. Sem `[n]`, a voz começa imediatamente.

- O `[n]` só vale no **início da linha**; em qualquer outro lugar o `[` é tratado como um caractere comum.
- Se o conteúdo entre colchetes não for um inteiro não negativo (por exemplo `[x]` ou `[-1]`), a geração falha com a mensagem "Atraso inválido!".
- Um espaço logo depois do `]` **não** é ignorado: ele é lido como o comando de espaço (dobra o volume, veja abaixo).

### Notas e durações

| Caractere | Nota |
| --------- | ---- |
| `A`       | Lá   |
| `B`       | Si   |
| `C`       | Dó   |
| `D`       | Ré   |
| `E`       | Mi   |
| `F`       | Fá   |
| `G`       | Sol  |

**Acidentes:** logo depois de uma nota maiúscula, `#` é sustenido e `b` (minúsculo) é bemol. Exemplos: `C#`, `Bb`, `F#`, `Eb`. O `H` não é mais uma nota.

**Duração:** escreva `:` e um dígito de 1 a 7 depois da nota (ou da pausa) para definir quanto ela dura. Exemplo: `A:3` é Lá com duração de semínima.

| Dígito | Figura       | Duração (em tempos) |
| ------ | ------------ | ------------------- |
| `1`    | Semibreve    | 4                   |
| `2`    | Mínima       | 2                   |
| `3`    | Semínima     | 1                   |
| `4`    | Colcheia     | 1/2                 |
| `5`    | Semicolcheia | 1/4                 |
| `6`    | Fusa         | 1/8                 |
| `7`    | Semifusa     | 1/16                |

- Sem `:n`, a nota dura uma semínima (1 tempo).
- A duração vale apenas para a nota em que foi escrita.
- Só os dígitos de 1 a 7 são aceitos. Um `:` seguido de qualquer outro caractere não é duração: ele troca o instrumento para Kalimba (veja a tabela de instrumentos).

### Silêncios e repetição

| Caractere                                                                                                                                          | Ação                                                                                                                |
| -------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `a` `b` `c` `d` `e` `f` `g` `h` (minúsculas)                                                                                                       | Pausa. Aceitam duração (`a:3`)                                                                                      |
| Qualquer outro caractere sem função (vogais `i` `o` `u`, demais consoantes, `H` maiúsculo, sinais não listados, `[` fora do início da linha, etc.) | Se o último comando processado foi uma nota (ou uma repetição), repete a última nota; caso contrário, faz uma pausa |

- A repetição e a pausa duram uma semínima (1 tempo), mesmo que a nota original tivesse outra duração.
- Espaços não interrompem a repetição.
- Trocas de instrumento, de oitava e de andamento, e as pausas, interrompem a repetição: o próximo "outro caractere" vira pausa.

### Oitava

| Caractere  | Ação                                                                                                            |
| ---------- | --------------------------------------------------------------------------------------------------------------- |
| `?` ou `.` | Sobe uma oitava (relativa à oitava base da voz). Se passar de 3 oitavas acima da base, volta para a oitava base |
| `V`        | Desce uma oitava (limitado a 3 oitavas abaixo da base)                                                          |

As notas são sempre limitadas ao intervalo MIDI de 0 a 127.

### Volume

| Caractere | Ação                                       |
| --------- | ------------------------------------------ |
| Espaço    | Dobra o volume da voz, até o máximo de 127 |

Não existe comando para diminuir o volume durante o texto; o volume inicial de cada voz é configurado na Tela de Edição.

### Andamento (BPM)

| Caractere | Ação                |
| --------- | ------------------- |
| `>`       | Aumenta o BPM em 10 |
| `<`       | Diminui o BPM em 10 |

O BPM é **global**: a mudança vale para todas as vozes a partir do ponto em que o caractere aparece. O BPM fica sempre entre 20 e 300.

### Instrumentos

Qualquer troca de instrumento vale para a voz em que ela aparece, a partir daquele ponto.

**Dígitos** (fora de uma duração `:n`):

| Caractere                          | Ação                                                                                                               |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Dígito par (`0` `2` `4` `6` `8`)   | Troca para o instrumento de número igual ao instrumento atual + valor do dígito (volta ao início se passar de 127) |
| Dígito ímpar (`1` `3` `5` `7` `9`) | Troca para Sinos Tubulares                                                                                         |

**Símbolos:**

| Caractere | Instrumento       | Caractere | Instrumento        |
| --------- | ----------------- | --------- | ------------------ |
| `!`       | Bandoneon         | `/`       | Guitarra elétrica  |
| `;`       | Sinos Tubulares   | `\`       | Violão (aço)       |
| `,`       | Agogô             | `\|`      | Baixo elétrico     |
| `@`       | Gaita de Foles    | `(`       | Banjo              |
| `$`       | Ondas do Mar      | `)`       | Flauta             |
| `%`       | Órgão de Tubos    | `{`       | Clarinete          |
| `&`       | Piano             | `}`       | Sax Soprano        |
| `*`       | Acordeão          | `~`       | Ocarina            |
| `-`       | Gaita (harmônica) | `^`       | Trompete           |
| `_`       | Violino           | `'`       | Tuba               |
| `+`       | Violoncelo        | `"`       | Marimba            |
| `=`       | Contrabaixo       | `` ` ``   | Xilofone           |
| `:`       | Kalimba           | `]`       | Conjunto de Cordas |

Cravo e Fagote são usados apenas como instrumentos iniciais das vozes 0 e 3. Na Tela de Edição é possível escolher qualquer um dos 128 instrumentos do General MIDI como instrumento inicial de cada voz.

## Exemplo de texto

C:3EGEC:2a:3aa:1aaaaaC:3EGEC:2a:3a_C:3EGEC:2
[8]?C:3EGEC:2a:3aa:1aaaVC:3EGEC:2a:3a)C:3EGEC:2
[16]??C:3EGEC:2a:3aa:1aVVC:3EGEC:2a:3a^C:3EGEC:2
[24] ???C:3EGEC:2a:3aVVVC:3EGEC:2a:3a+C:3EGEC:2
