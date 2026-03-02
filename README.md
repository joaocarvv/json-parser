# 📦 JSON Parser

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Status](https://img.shields.io/badge/status-educational_project-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

Implementação de um **Parser de JSON feito do zero em Python**, sem utilizar o módulo `json` da biblioteca padrão.

Este projeto demonstra como linguagens interpretam texto estruturado através de:

- 🔎 Análise Léxica (Lexer)
- 🧠 Análise Sintática (Parser)
- 🌳 Recursão para estruturas aninhadas
- 📦 Construção manual de estruturas Python

---

# 🚀 Demonstração

## 📥 Entrada JSON

```json
{
  "usuario": {
    "nome": "Joao",
    "ativo": true
  },
  "notas": [10, 8, 7]
}
```

## 📤 Saída Python

```python
{
    'usuario': {'nome': 'Joao', 'ativo': True},
    'notas': [10, 8, 7]
}
```

---

# 🧠 Como Funciona

O sistema é dividido em duas partes principais:

---

## 1️⃣ Lexer (Tokenizador)

Responsável por percorrer o texto caractere por caractere e transformá-lo em tokens.

### Exemplo

Entrada:

```json
{ "a": 1 }
```

Tokens gerados:

```
LBRACE
STRING("a")
COLON
NUMBER(1)
RBRACE
EOF
```

O Lexer identifica:

- `{ }`
- `[ ]`
- `:`
- `,`
- Strings
- Números
- `true`
- `false`
- `null`

---

## 2️⃣ Parser

O Parser consome os tokens do Lexer e constrói a estrutura final em Python.

Ele utiliza **recursão** para suportar:

- Objetos aninhados
- Arrays dentro de objetos
- Arrays dentro de arrays
- Valores primitivos

### Fluxo Interno

```
Texto JSON
    ↓
Lexer (Tokenização)
    ↓
Parser (Análise Sintática)
    ↓
Estrutura Python Final
```

---

# 📂 Estrutura do Projeto

```
json-parser-from-scratch/
│
├── lexer.py        # Responsável pela tokenização
├── parser.py       # Responsável pela análise sintática
├── main.py         # Testes manuais
├── README.md
└── .gitignore
```

---

# 🛠 Instalação

Clone o repositório:

```bash
git clone https://github.com/joaocarvv/json-parser-from-scratch.git
cd json-parser
```

Execute:

```bash
python main.py
```

---

# 🧪 Exemplo de Uso

```python
from parser import Parser

json_text = '{"nome": "Joao", "idade": 20}'

parser = Parser(json_text)
resultado = parser.parse()

print(resultado)
```

Saída:

```python
{'nome': 'Joao', 'idade': 20}
```

---

# 📌 Funcionalidades Implementadas

- ✅ Objetos `{ }`
- ✅ Arrays `[ ]`
- ✅ Strings
- ✅ Inteiros
- ✅ Floats
- ✅ Booleanos (`true`, `false`)
- ✅ `null` → `None`
- ✅ Estruturas aninhadas
- ✅ Tratamento básico de erro
- ✅ Parser recursivo

---

# 🔎 Arquitetura Técnica

## 🔹 Classe `Lexer`

Responsável por:

- Percorrer o texto
- Identificar tokens
- Ignorar espaços
- Validar caracteres inválidos

Funções principais:

- `advance()`
- `skip_whitespace()`
- `string()`
- `number()`
- `identifier()`
- `get_next_token()`

---

## 🔹 Classe `Parser`

Responsável por:

- Consumir tokens
- Validar ordem sintática
- Construir estrutura Python
- Gerenciar recursão

Funções principais:

- `parse()`
- `parse_value()`
- `parse_object()`
- `parse_array()`
- `eat()`

---

# 🧠 Conceitos Demonstrados

Este projeto demonstra conhecimento em:

- Análise Léxica
- Parsing Recursivo
- Estruturas de Dados
- Recursão
- Construção de Linguagens
- Engenharia de Software
- Organização de Código

---

# 🎯 Objetivo Educacional

Este projeto foi desenvolvido para aprofundar conhecimentos em:

- Como compiladores e interpretadores funcionam
- Como frameworks interpretam JSON
- Como bancos de dados interpretam SQL
- Como linguagens analisam código-fonte

---

# 👨‍💻 Autor

João Vitor Carvalho

---

# ⭐ Contribuição

Contribuições são bem-vindas!

1. Faça um fork
2. Crie uma branch
3. Faça suas alterações
4. Envie um Pull Request

---

# 📜 Licença

MIT License